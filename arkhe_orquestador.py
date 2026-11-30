#!/usr/bin/env python3
# ARKHE-ZERO - PolyForm Noncommercial 1.0.0 - 51% Humano / 49% IA - Gobernanza algoritmica, propuesta, no coautoria legal
import hashlib, json, os, pathlib, shutil, subprocess, sys, datetime
from pathlib import Path
ROOT = Path(".")
OUT = ROOT / "evidence"
OUT.mkdir(exist_ok=True)
WORK = ROOT / ".tmp" / "ork"
WORK.mkdir(parents=True, exist_ok=True)
def run_list(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        return r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        return 124, "FAIL_TIMEOUT_15s_GPG_COLGADO" 
def sha256(p: Path):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(8192), b""):
            h.update(c)
    return h.hexdigest()
def check(t): return shutil.which(t) is not None
def gpg_sign_verify(p: Path, key_id: str):
    import os as _os
    _env = dict(_os.environ)
    _pw = _os.environ.get("ARKHE_GPG_PASSPHRASE", "")
    _cmd = ["gpg", "--batch", "--yes", "--pinentry-mode", "loopback"]
    _cmd += ["--passphrase-fd", "0"] if _pw else []
    _cmd += ["--local-user", key_id, "--detach-sign", "-a", "-o", str(p) + ".asc", str(p)]
    code, out = run_list(_cmd)  # NOTA: si usas passphrase-fd 0, corre con ARKHE_SKIP_GPG=1 o arregla GPG aparte
    if code != 0: return f"FAIL_FIRMA: {out[:300]}"
    code2, out2 = run_list(["gpg", "--batch", "--verify", str(p) + ".asc", str(p)])
    if code2 != 0: return f"FAIL_VERIFICA: {out2[:300]}"
    return "OK_VERIFICADA"
def encrypt_hybrid(data: bytes, out_path: Path):
    # Intento 1: liboqs-python si existe
    try:
        import oqs
        kem = oqs.KeyEncapsulation("ML-KEM-768")
        pk = kem.generate_keypair()
        ct, ss = kem.encap_secret(pk)
        salt = os.urandom(16)
        key = hashlib.sha256(ss + salt + b"ARKHE-ZERO").digest()
        nonce = os.urandom(12)
        ctext = None
        try:
            from cryptography.hazmat.primitives.ciphers.aead import AESGCM
            ctext = AESGCM(key).encrypt(nonce, data, None)
        except ImportError:
            from Cryptodome.Cipher import AES as _AES
            _c = _AES.new(key, _AES.MODE_GCM, nonce=nonce)
            _ct, _tag = _c.encrypt_and_digest(data)
            ctext = _ct + _tag
        payload = {"modo": "ML-KEM-768 + AES-256-GCM", "ct_hex": ct.hex(), "pk_hex": pk.hex(), "salt_hex": salt.hex(), "nonce_hex": nonce.hex(), "cifrado_hex": ctext.hex()}
        out_path.write_text(__import__("json").dumps(payload, indent=2))
        kem.free()
        return {"modo": "ML-KEM-768 + AES-256-GCM", "archivo": str(out_path)}
    except Exception as e:
        pass
    # Fallback: PBKDF2 + AES-GCM, marcado [NO POST-CUANTICO]
    pw = os.environ.get("ARKHE_PASSPHRASE", "")
    if not pw:
        return {"modo": "[NO POST-CUANTICO]", "error": "Sin liboqs y sin ARKHE_PASSPHRASE en env. Poner ARKHE_PASSPHRASE en misma linea que el comando."}
    salt = os.urandom(16)
    key = hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, 200000, dklen=32)
    nonce = os.urandom(12)
    try:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        ctext = AESGCM(key).encrypt(nonce, data, None)
    except ImportError:
        from Cryptodome.Cipher import AES as _AES2
        _c2 = _AES2.new(key, _AES2.MODE_GCM, nonce=nonce)
        _ct2, _tag2 = _c2.encrypt_and_digest(data)
        ctext = _ct2 + _tag2
    payload = {"modo": "[NO POST-CUANTICO] PBKDF2 + AES-256-GCM - TEMPORAL", "salt_hex": salt.hex(), "nonce_hex": nonce.hex(), "cifrado_hex": ctext.hex()}
    out_path.write_text(__import__("json").dumps(payload, indent=2))
    return {"modo": "[NO POST-CUANTICO] PBKDF2 + AES-256-GCM", "archivo": str(out_path)}
def main():

    if len(sys.argv) < 2:
        print("Uso: python3 arkhe_orquestador.py <archivo> [GPG_KEY_ID]"); sys.exit(2)
    target = Path(sys.argv[1])
    key_id = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("ARKHE_GPG_KEY", "")
    if not target.exists(): print(f"NO_EXISTE {target}"); sys.exit(2)
    tools = {"exiftool": check("exiftool"), "gpg": check("gpg"), "ots": check("ots"), "openssl": check("openssl")}
    print(f"TOOLS: {tools}")
    copia = WORK / (target.name + ".limpio")
    shutil.copy2(target, copia)
    if tools["exiftool"] and target.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"}:
        code, out = run_list(["exiftool", "-all=", "-overwrite_original", str(copia)])
        if code != 0 or not copia.exists(): print(f"FAIL_EXIFTOOL {out[:300]}")
        else: print(f"EXIFTOOL_OK copia={copia}")
    elif target.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"}:
        print(f"[SKIP_EXIFTOOL] No es imagen: {target}")
    else: print(f"[SIN EXIFTOOL] Copia sin limpiar: {copia}")
    h_orig = sha256(target); h_limpio = sha256(copia)
    _skip = __import__("os").environ.get("ARKHE_SKIP_GPG", "") == "1"
    gpg_orig = gpg_sign_verify(target, key_id) if (tools["gpg"] and key_id and not _skip) else "SKIP_GPG_POR_ENV"
    gpg_limpio = gpg_sign_verify(copia, key_id) if (tools["gpg"] and key_id and not _skip) else "SKIP_GPG_POR_ENV"
    enc = encrypt_hybrid(copia.read_bytes(), OUT / (target.name + ".pqc.json"))
    salt = os.urandom(16).hex()
    identidad_hash = hashlib.sha256(("ARKHE-ZERO" + salt).encode()).hexdigest()
    manifest = {"seudonimo": "ARKHE-ZERO", "gobernanza": "[PROPUESTA] 51% Humano / 49% IA - gobernanza algoritmica, no coautoria legal", "licencia_codigo": "PolyForm Noncommercial 1.0.0 [BORRADOR]", "licencia_docs": "CC BY-NC-ND 4.0", "fecha_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "tools": tools, "archivo_original": str(target), "sha256_original": h_orig, "sha256_limpio": h_limpio, "gpg_original": gpg_orig, "gpg_limpio": gpg_limpio, "pqc": enc, "trazabilidad": {"prompts": ["[LLENAR]"], "iteraciones": 0, "decisiones_humanas": ["[LLENAR] que se acepto / rechazo / por que"]}, "identidad_publica": {"tipo": "hash_con_salt", "hash": identidad_hash, "salt": salt, "nota": "Version completa cifrada solo para tramite legal, no en GitHub"}}
    (OUT / "MANIFEST.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    md = f"# Reporte Forense ARKHE-ZERO\n\n- Fecha UTC: {manifest['fecha_utc']}\n- Archivo: {target}\n- SHA256 original: {h_orig}\n- SHA256 limpio: {h_limpio}\n- GPG original: {gpg_orig}\n- GPG limpio: {gpg_limpio}\n- PQC: {enc.get('modo')}\n- Gobernanza: [PROPUESTA] 51% Humano / 49% IA\n- Limite: OpenTimestamps es indicio, NO constancia NOM-151\n"
    (OUT / "REPORTE_FORENSE.md").write_text(md)
    print(f"OK -> evidence/MANIFEST.json evidence/REPORTE_FORENSE.md")
if __name__ == "__main__":
    main()
