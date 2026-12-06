'use strict';
// Original BPS decoder. Format reference: Sir-Walrus/Flips, bps_spec.md.
// Only the player's own base dump can reconstruct the output.
const BpsPatcher = (() => {
  const table = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    table[n] = c >>> 0;
  }
  function crc32(data) {
    let c = 0xffffffff;
    for (const byte of data) c = table[(c ^ byte) & 255] ^ (c >>> 8);
    return (c ^ 0xffffffff) >>> 0;
  }
  function apply(source, patch) {
    if (!(source instanceof Uint8Array) || !(patch instanceof Uint8Array)) throw new Error('Expected binary input.');
    if (patch.length < 19 || String.fromCharCode(...patch.subarray(0, 4)) !== 'BPS1') throw new Error('Invalid BPS patch.');
    const end = patch.length - 12;
    const footer = new DataView(patch.buffer, patch.byteOffset + end, 12);
    if (crc32(patch.subarray(0, patch.length - 4)) !== footer.getUint32(8, true)) throw new Error('Patch checksum failed. Download a fresh patch.');
    let cursor = 4;
    function number() {
      let value = 0, shift = 1;
      for (let i = 0; i < 8; i++) {
        if (cursor >= end) throw new Error('Truncated BPS patch.');
        const byte = patch[cursor++];
        value += (byte & 127) * shift;
        if (!Number.isSafeInteger(value)) throw new Error('Invalid BPS number.');
        if (byte & 128) return value;
        shift *= 128;
        value += shift;
      }
      throw new Error('BPS number exceeds supported size.');
    }
    const sourceSize = number(), targetSize = number(), metadataSize = number();
    if (source.length !== sourceSize || crc32(source) !== footer.getUint32(0, true)) throw new Error('The base ROM does not match this patch. Use clean Japanese Emerald.');
    if (targetSize > 64 * 1024 * 1024 || targetSize < 1 || metadataSize > end - cursor) throw new Error('Invalid BPS sizes.');
    cursor += metadataSize;
    const output = new Uint8Array(targetSize);
    let offset = 0, sourceRelative = 0, targetRelative = 0;
    while (offset < targetSize) {
      const command = number(), action = command % 4, length = Math.floor(command / 4) + 1;
      if (length > targetSize - offset) throw new Error('BPS output exceeds expected size.');
      if (action === 0) {
        if (offset + length > source.length) throw new Error('BPS source read is out of range.');
        output.set(source.subarray(offset, offset + length), offset);
        offset += length;
      } else if (action === 1) {
        if (length > end - cursor) throw new Error('BPS literal read is out of range.');
        output.set(patch.subarray(cursor, cursor + length), offset);
        cursor += length; offset += length;
      } else {
        const encoded = number(), delta = Math.floor(encoded / 2) * (encoded % 2 ? -1 : 1);
        if (action === 2) {
          sourceRelative += delta;
          if (sourceRelative < 0 || sourceRelative + length > source.length) throw new Error('BPS source copy is out of range.');
          output.set(source.subarray(sourceRelative, sourceRelative + length), offset);
          sourceRelative += length; offset += length;
        } else {
          targetRelative += delta;
          if (targetRelative < 0 || targetRelative >= offset) throw new Error('BPS target copy is out of range.');
          for (let i = 0; i < length; i++) output[offset++] = output[targetRelative++];
        }
      }
    }
    if (cursor !== end || crc32(output) !== footer.getUint32(4, true)) throw new Error('Output verification failed. No ROM was saved.');
    return output;
  }
  return {apply, crc32};
})();
if (typeof module !== 'undefined' && module.exports) module.exports = BpsPatcher;

if (typeof document !== 'undefined') {
  const fileInput = document.getElementById('base-rom');
  const button = document.getElementById('patch-button');
  const status = document.getElementById('patch-status');
  const download = document.getElementById('patched-download');
  let objectUrl;
  function clearDownload() {
    if (objectUrl) URL.revokeObjectURL(objectUrl);
    objectUrl = undefined;
    download.removeAttribute('href');
    download.hidden = true;
  }
  async function digest(name, bytes) {
    return [...new Uint8Array(await crypto.subtle.digest(name, bytes))].map(x => x.toString(16).padStart(2, '0')).join('');
  }
  fileInput.addEventListener('change', () => {
    clearDownload();
    button.disabled = !fileInput.files.length;
    status.textContent = fileInput.files.length ? 'Ready. Your file will be checked locally before patching.' : 'Choose an uncompressed .gba file to begin.';
  });
  button.addEventListener('click', async () => {
    const file = fileInput.files[0];
    if (!file) return;
    clearDownload(); button.disabled = true; fileInput.disabled = true;
    try {
      if (!globalThis.crypto?.subtle) throw new Error('Use the HTTPS website or localhost to enable checksum verification. You can also download the BPS for a standalone patcher.');
      if (file.size !== 16777216) throw new Error('Expected a clean 16 MiB Japanese Emerald .gba. Extract archives first; patched and English ROMs are incompatible.');
      status.textContent = 'Checking your base ROM locally…';
      const source = new Uint8Array(await file.arrayBuffer());
      if (await digest('SHA-1', source) !== 'd7cf8f156ba9c455d164e1ea780a6bf1945465c2') throw new Error('Base SHA-1 mismatch. This patch needs the exact clean Japanese Emerald dump listed beside the patcher.');
      const manifestResponse = await fetch('release.json');
      if (!manifestResponse.ok) throw new Error('Could not load release information. Please retry or use the standalone BPS.');
      const manifest = await manifestResponse.json();
      status.textContent = 'Downloading the patch. Your ROM stays on this device…';
      const response = await fetch('downloads/Emerald-Japanese-Trainer-v0.1.0-beta.1.bps');
      if (!response.ok) throw new Error('Could not download the patch. Please retry or use the standalone BPS.');
      const patch = new Uint8Array(await response.arrayBuffer());
      if (await digest('SHA-256', patch) !== manifest.patch.sha256) throw new Error('Patch SHA-256 mismatch. Please retry with a fresh download.');
      status.textContent = 'Applying the patch and verifying the result…';
      // Yield for the status message before the bounded local decoding work.
      await new Promise(resolve => setTimeout(resolve, 0));
      const output = BpsPatcher.apply(source, patch);
      if (output.length !== manifest.output.bytes || await digest('SHA-256', output) !== manifest.output.sha256) throw new Error('Output hash mismatch. No ROM was saved.');
      objectUrl = URL.createObjectURL(new Blob([output], {type:'application/octet-stream'}));
      download.href = objectUrl;
      download.download = 'Emerald-Japanese-Trainer-v0.1.0-beta.1.gba';
      download.hidden = false;
      status.textContent = 'Verified: 32 MiB, matching the release SHA-256. Save the file below, then open it in your emulator.';
    } catch (error) {
      status.textContent = error.message || 'Patching failed. Try the standalone BPS download.';
    } finally {
      button.disabled = !fileInput.files.length; fileInput.disabled = false;
    }
  });
}
