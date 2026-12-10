# Notas de SSH y Llaves (Día 17)

## Mi llave y verificación con GitHub
* **Tipo y longitud de llave:** ED25519 de 256 bits (`SHA256:z49uBvdpR3gHe0XYVTH2+oMmar5uC\c3UbH279316i78`, sin copiar la llave completa por seguridad).
* **Respuesta de `ssh -T git@github.com`:** `Hi IA-OpenHar! You've successfully authenticated, but GitHub does not provide shell access.`
* **Huella del servidor (`Server host key`):** Coincidió con la huella oficial ED25519 de GitHub (`SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU`).

## Configuración de `~/.ssh/config`
* **`Host github.com`:** Define el servidor o dominio al que aplican las reglas siguientes.
* **`IdentityFile ~/.ssh/id_ed25519`:** Indica la ruta exacta de la llave privada que SSH debe usar para autenticarse.
* **`AddKeysToAgent yes`:** Agrega automáticamente la llave al agente SSH en memoria para no pedir la frase de paso cada vez.
* **`UseKeychain yes`:** Guarda y recupera la frase de paso directamente desde el Llavero (Keychain) de macOS.

## Frontera de hoy · B3
* **Tipo de llave del servidor (`Server host key`):** `ssh-ed25519` (curva Edwards25519). No usó ECDSA (curva NIST P-256).
