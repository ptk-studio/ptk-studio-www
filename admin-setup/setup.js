// The admin password setup page. It only ever MAKES a password in this browser: a long random
// one, and a slow salted hash of it to send. It never accepts a password anyone thought of, and
// it sends nothing anywhere (the page's CSP forbids it).
//
// The hash format is shared with the app (src/admin/password.ts):
//   pbkdf2-sha256$600000$<salt base64url>$<hash base64url>
// PBKDF2-SHA256 with 600,000 rounds is OWASP's recommended setting for a password like this;
// browsers and Node both have it, so there is no outside script.

const ITERATIONS = 600000;
const PASSWORD_LENGTH = 24;
// 58 characters (no 0/O/1/l/I) => about 5.86 bits each => 24 * 5.86 = about 140 random bits,
// comfortably over the 119 bits the design requires.
const ALPHABET = "abcdefghijkmnopqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789";

const $ = (id) => document.getElementById(id);

/** `n` random characters, each uniform over the alphabet (rejection sampling, so no modulo bias). */
function randomCharacters(n) {
  const out = [];
  while (out.length < n) {
    const bytes = crypto.getRandomValues(new Uint8Array(n * 2));
    for (const byte of bytes) {
      if (byte >= 256 - (256 % ALPHABET.length)) continue; // discard the biased tail
      out.push(ALPHABET[byte % ALPHABET.length]);
      if (out.length === n) break;
    }
  }
  return out.join("");
}

function toBase64Url(bytes) {
  let binary = "";
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

async function makeHash(password) {
  const salt = crypto.getRandomValues(new Uint8Array(16));
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(password), { name: "PBKDF2" }, false, ["deriveBits"]);
  const bits = await crypto.subtle.deriveBits({ name: "PBKDF2", salt, iterations: ITERATIONS, hash: "SHA-256" }, key, 256);
  return `pbkdf2-sha256$${ITERATIONS}$${toBase64Url(salt)}$${toBase64Url(new Uint8Array(bits))}`;
}

async function make() {
  const makeButton = $("make");
  const copyButton = $("copy");
  makeButton.disabled = true;
  makeButton.textContent = "Making…";
  try {
    const password = randomCharacters(PASSWORD_LENGTH);
    const hash = await makeHash(password);
    $("password").textContent = password;
    $("hash").value = hash;
    $("result").hidden = false;
    $("copied").hidden = true;
    copyButton.disabled = false;
    makeButton.textContent = "Make another";
  } catch {
    $("unsupported").hidden = false;
    makeButton.textContent = "Make password";
  } finally {
    makeButton.disabled = false;
  }
}

async function copy() {
  const text = $("hash").value;
  try {
    await navigator.clipboard.writeText(text);
    $("copied").hidden = false;
  } catch {
    // No clipboard permission: select the text so the reader can copy it by hand.
    $("hash").focus();
    $("hash").select();
  }
}

if (!window.crypto?.subtle) {
  $("unsupported").hidden = false;
  $("make").disabled = true;
} else {
  $("make").addEventListener("click", make);
  $("copy").addEventListener("click", copy);
}
