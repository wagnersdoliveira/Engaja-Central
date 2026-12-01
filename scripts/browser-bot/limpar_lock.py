import os
import shutil

# Remove o arquivo Singleton lock se existir no diretório de perfil
lock_file = os.path.abspath("./_browser_profile/SingletonLock")
if os.path.exists(lock_file):
    try:
        os.remove(lock_file)
        print("SingletonLock removido com sucesso.")
    except Exception as e:
        print(f"Não foi possível remover o lock: {e}")
