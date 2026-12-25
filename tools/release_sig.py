#!/usr/bin/env python3
"""Sign and verify Audit Workbench releases.

Each release is signed twice, over one list of SHA-384 file hashes:
  - ML-DSA-65 (FIPS 204), a post-quantum signature
  - Ed25519 (RFC 8032), a classical signature
A copy verifies only if both signatures are valid and every file matches.

Needs Python 3.9 or later and the cryptography package, version 48 or later:
    pip install "cryptography>=48"

Anyone can check a copy:
    python tools/release_sig.py verify [FOLDER] --expect FINGERPRINT --expect FINGERPRINT
    (add --partial when the folder holds only some of the files, such as index.html)

The maintainer creates keys once and signs each release:
    python tools/release_sig.py keygen KEYFILE [--repo FOLDER]
    python tools/release_sig.py sign KEYFILE [--repo FOLDER]

Keep KEYFILE outside the repository. It holds both private keys, encrypted with
your passphrase (scrypt, then AES-256-GCM). For unattended use, the passphrase
can come from the AW_SIGNING_PASSPHRASE environment variable.
"""
import argparse
import base64
import datetime
import getpass
import hashlib
import json
import os
import sys

FORMAT_SIG = "audit-workbench-release-signature/1"
FORMAT_KEYS = "audit-workbench-release-keys/1"
FORMAT_SECRET = "audit-workbench-signing-keys/1"
CONTEXT = b"audit-workbench-release/1"  # ML-DSA context string (FIPS 204, section 5.2)
SIG_FILE = "release.sig.json"
KEYS_FILE = "release-keys.json"
SKIP_DIRS = {".git"}
SKIP_FILES = {SIG_FILE, KEYS_FILE}
SCRYPT = {"n": 2 ** 17, "r": 8, "p": 1}  # about 128 MB of memory per attempt
MIN_PASSPHRASE = 12


def crypto():
    try:
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric import ed25519, mldsa
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        from cryptography.exceptions import InvalidSignature, InvalidTag
    except ImportError:
        sys.exit('This needs the cryptography package, version 48 or later:  pip install "cryptography>=48"')
    return serialization, ed25519, mldsa, AESGCM, InvalidSignature, InvalidTag


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def b64(data):
    return base64.b64encode(data).decode("ascii")


def unb64(text):
    return base64.b64decode(text.encode("ascii"), validate=True)


def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def fingerprint(public_key):
    serialization = crypto()[0]
    der = public_key.public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    return "sha256:" + hashlib.sha256(der).hexdigest()


def public_pem(public_key):
    serialization = crypto()[0]
    return public_key.public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo).decode("ascii")


def ask_passphrase(confirm):
    env = os.environ.get("AW_SIGNING_PASSPHRASE")
    if env:
        return env
    first = getpass.getpass("Passphrase for the signing keys: ")
    if confirm:
        if len(first) < MIN_PASSPHRASE:
            sys.exit("Use a passphrase of at least %d characters (a few random words works well)." % MIN_PASSPHRASE)
        if getpass.getpass("Type it again: ") != first:
            sys.exit("The passphrases didn't match. Nothing was written.")
    return first


def derive(passphrase, salt, params):
    return hashlib.scrypt(passphrase.encode("utf-8"), salt=salt, n=params["n"], r=params["r"], p=params["p"],
                          maxmem=512 * 1024 * 1024, dklen=32)


def release_files(folder):
    found = []
    for root, dirs, names in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in names:
            rel = os.path.relpath(os.path.join(root, name), folder).replace(os.sep, "/")
            if rel not in SKIP_FILES:
                found.append(rel)
    return sorted(found)


def file_digest(path):
    h = hashlib.sha384()
    size = 0
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 16), b""):
            h.update(block)
            size += len(block)
    return h.hexdigest(), size


def safe_path(folder, rel):
    if rel.startswith(("/", "\\")) or ".." in rel.replace("\\", "/").split("/") or ":" in rel:
        raise ValueError("unsafe path in the signed list: " + rel)
    return os.path.join(folder, *rel.split("/"))


def load_public_keys(folder):
    serialization = crypto()[0]
    path = os.path.join(folder, KEYS_FILE)
    if not os.path.exists(path):
        sys.exit("No %s in %s." % (KEYS_FILE, folder))
    data = read_json(path)
    if data.get("format") != FORMAT_KEYS:
        sys.exit("%s is not an Audit Workbench key file." % KEYS_FILE)
    keys = {}
    for entry in data.get("keys", []):
        key = serialization.load_pem_public_key(entry["public_key_pem"].encode("ascii"))
        fpr = fingerprint(key)
        if fpr != entry.get("fingerprint"):
            sys.exit("%s: the %s fingerprint doesn't match its key." % (KEYS_FILE, entry.get("alg")))
        keys[entry["alg"]] = (key, fpr)
    if set(keys) != {"ML-DSA-65", "Ed25519"}:
        sys.exit("%s must hold one ML-DSA-65 key and one Ed25519 key." % KEYS_FILE)
    return keys


def cmd_keygen(args):
    serialization, ed25519, mldsa, AESGCM, _, _ = crypto()
    repo = os.path.abspath(args.repo)
    keyfile = os.path.abspath(args.keyfile)
    try:
        inside = os.path.commonpath([repo, keyfile]) == repo
    except ValueError:  # different drives on Windows
        inside = False
    if inside:
        sys.exit("Put the key file outside the repository, so it can never be committed by mistake.")
    if os.path.exists(keyfile):
        sys.exit("%s already exists. Nothing was changed." % keyfile)
    if os.path.exists(os.path.join(repo, KEYS_FILE)) and not args.replace:
        sys.exit("%s already has %s. Add --replace only if you mean to change keys; anyone who "
                 "pinned the old fingerprints will need the new ones." % (repo, KEYS_FILE))
    passphrase = ask_passphrase(confirm=True)
    ml = mldsa.MLDSA65PrivateKey.generate()
    ed = ed25519.Ed25519PrivateKey.generate()
    created = now()
    fpr_ml, fpr_ed = fingerprint(ml.public_key()), fingerprint(ed.public_key())
    salt, nonce = os.urandom(16), os.urandom(12)
    header = {"format": FORMAT_SECRET, "created": created,
              "kdf": dict(SCRYPT, name="scrypt", salt=b64(salt)), "cipher": "AES-256-GCM", "nonce": b64(nonce),
              "keys": [{"alg": "ML-DSA-65", "fingerprint": fpr_ml, "stored": "32-byte seed"},
                       {"alg": "Ed25519", "fingerprint": fpr_ed, "stored": "32-byte private key"}]}
    secret = ml.private_bytes_raw() + ed.private_bytes_raw()
    ciphertext = AESGCM(derive(passphrase, salt, SCRYPT)).encrypt(nonce, secret, canonical(header))
    fd = os.open(keyfile, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(dict(header, ciphertext=b64(ciphertext)), f, indent=2)
    public = {"format": FORMAT_KEYS, "created": created,
              "keys": [{"alg": "ML-DSA-65", "fingerprint": fpr_ml, "public_key_pem": public_pem(ml.public_key())},
                       {"alg": "Ed25519", "fingerprint": fpr_ed, "public_key_pem": public_pem(ed.public_key())}]}
    with open(os.path.join(repo, KEYS_FILE), "w", encoding="utf-8", newline="\n") as f:
        json.dump(public, f, indent=2)
        f.write("\n")
    print("Private keys:  %s (keep it and the passphrase safe; back both up offline)" % keyfile)
    print("Public keys:   %s" % os.path.join(repo, KEYS_FILE))
    print("Fingerprints to publish somewhere other than this repository:")
    print("  ML-DSA-65  %s" % fpr_ml)
    print("  Ed25519    %s" % fpr_ed)


def load_private_keys(keyfile, expected):
    serialization, ed25519, mldsa, AESGCM, _, InvalidTag = crypto()
    data = read_json(keyfile)
    if data.get("format") != FORMAT_SECRET:
        sys.exit("%s is not an Audit Workbench signing key file." % keyfile)
    header = {k: v for k, v in data.items() if k != "ciphertext"}
    kdf = data["kdf"]
    if kdf.get("name") != "scrypt" or data.get("cipher") != "AES-256-GCM":
        sys.exit("Unsupported key protection in %s." % keyfile)
    key = derive(ask_passphrase(confirm=False), unb64(kdf["salt"]), kdf)
    try:
        secret = AESGCM(key).decrypt(unb64(data["nonce"]), unb64(data["ciphertext"]), canonical(header))
    except InvalidTag:
        sys.exit("Wrong passphrase, or the key file has been changed.")
    ml = mldsa.MLDSA65PrivateKey.from_seed_bytes(secret[:32])
    ed = ed25519.Ed25519PrivateKey.from_private_bytes(secret[32:64])
    if fingerprint(ml.public_key()) != expected["ML-DSA-65"][1] or fingerprint(ed.public_key()) != expected["Ed25519"][1]:
        sys.exit("These private keys don't match %s in the repository." % KEYS_FILE)
    return ml, ed


def cmd_sign(args):
    repo = os.path.abspath(args.repo)
    public = load_public_keys(repo)
    ml, ed = load_private_keys(os.path.abspath(args.keyfile), public)
    files = []
    for rel in release_files(repo):
        digest, size = file_digest(safe_path(repo, rel))
        files.append({"path": rel, "sha384": digest, "size": size})
    statement = {"format": FORMAT_SIG, "created": now(), "context": CONTEXT.decode("ascii"),
                 "keys": [public["ML-DSA-65"][1], public["Ed25519"][1]], "files": files}
    message = canonical(statement)
    sig_ml = ml.sign(message, CONTEXT)
    sig_ed = ed.sign(message)
    public["ML-DSA-65"][0].verify(sig_ml, message, CONTEXT)
    public["Ed25519"][0].verify(sig_ed, message)
    out = {"format": FORMAT_SIG, "statement": b64(message),
           "signatures": [{"alg": "ML-DSA-65", "key": public["ML-DSA-65"][1], "signature": b64(sig_ml)},
                          {"alg": "Ed25519", "key": public["Ed25519"][1], "signature": b64(sig_ed)}]}
    with open(os.path.join(repo, SIG_FILE), "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=2)
        f.write("\n")
    print("Signed %d files with ML-DSA-65 and Ed25519. Wrote %s." % (len(files), os.path.join(repo, SIG_FILE)))


def cmd_verify(args):
    _, _, _, _, InvalidSignature, _ = crypto()
    folder = os.path.abspath(args.folder)
    public = load_public_keys(folder)
    fprs = {public["ML-DSA-65"][1], public["Ed25519"][1]}
    problems, warnings = [], []
    if args.expect:
        expected = {e.strip().lower() for e in args.expect}
        if not fprs <= expected:
            sys.exit("FAILED: the keys in %s are not the ones you expected:\n  %s" % (KEYS_FILE, "\n  ".join(sorted(fprs))))
    else:
        warnings.append("Fingerprints were not checked. Pass both published fingerprints with --expect, "
                        "or anyone who can change this folder could have replaced the keys.")
    path = os.path.join(folder, SIG_FILE)
    if not os.path.exists(path):
        sys.exit("FAILED: no %s in %s." % (SIG_FILE, folder))
    data = read_json(path)
    if data.get("format") != FORMAT_SIG:
        sys.exit("FAILED: %s is not an Audit Workbench signature file." % SIG_FILE)
    message = unb64(data["statement"])
    sigs = {s["alg"]: s for s in data.get("signatures", [])}
    for alg in ("ML-DSA-65", "Ed25519"):
        s = sigs.get(alg)
        if not s:
            sys.exit("FAILED: the %s signature is missing." % alg)
        if s.get("key") != public[alg][1]:
            sys.exit("FAILED: the %s signature names a different key." % alg)
        try:
            if alg == "ML-DSA-65":
                public[alg][0].verify(unb64(s["signature"]), message, CONTEXT)
            else:
                public[alg][0].verify(unb64(s["signature"]), message)
        except InvalidSignature:
            sys.exit("FAILED: the %s signature is not valid." % alg)
    statement = json.loads(message.decode("utf-8"))
    if statement.get("format") != FORMAT_SIG or statement.get("context") != CONTEXT.decode("ascii"):
        sys.exit("FAILED: the signed statement is not an Audit Workbench release statement.")
    if set(statement.get("keys", [])) != fprs:
        sys.exit("FAILED: the signed statement names different keys.")
    checked = 0
    listed = set()
    for entry in statement["files"]:
        rel = entry["path"]
        listed.add(rel)
        try:
            full = safe_path(folder, rel)
        except ValueError as e:
            problems.append(str(e))
            continue
        if not os.path.exists(full):
            (warnings if args.partial else problems).append("%s is missing" % rel)
            continue
        digest, size = file_digest(full)
        if digest != entry["sha384"] or size != entry["size"]:
            problems.append("%s has changed since it was signed" % rel)
        else:
            checked += 1
    for rel in release_files(folder):
        if rel not in listed:
            warnings.append("%s is not covered by the signature" % rel)
    print("Signed on %s with ML-DSA-65 %s and Ed25519 %s" % (statement["created"], public["ML-DSA-65"][1], public["Ed25519"][1]))
    for w in warnings:
        print("Note: " + w)
    if problems or checked == 0:
        for p in problems or ["no signed files were found here"]:
            print("FAILED: " + p)
        sys.exit(1)
    print("OK: both signatures are valid and %s." % ("1 file matches" if checked == 1 else "%d files match" % checked))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Sign and verify Audit Workbench releases (ML-DSA-65 + Ed25519).")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("keygen", help="create the two signing key pairs")
    p.add_argument("keyfile", help="where to write the encrypted private keys (outside the repository)")
    p.add_argument("--repo", default=".", help="repository folder for %s (default: .)" % KEYS_FILE)
    p.add_argument("--replace", action="store_true", help="replace existing public keys")
    p.set_defaults(func=cmd_keygen)
    p = sub.add_parser("sign", help="sign every file in the repository folder")
    p.add_argument("keyfile")
    p.add_argument("--repo", default=".")
    p.set_defaults(func=cmd_sign)
    p = sub.add_parser("verify", help="check a copy against its signatures")
    p.add_argument("folder", nargs="?", default=".")
    p.add_argument("--expect", action="append", metavar="FINGERPRINT", help="a published key fingerprint (give both)")
    p.add_argument("--partial", action="store_true", help="allow signed files to be missing, such as when checking index.html alone")
    p.set_defaults(func=cmd_verify)
    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
