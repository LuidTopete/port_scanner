import socket
import sys

def scan_ports(target):
    print("=" * 50)
    print("   PORT SCANNER + BANNER GRABBER")
    print("=" * 50)
    print(f"\nEscaneando objetivo: {target}")
    print("Escaneando puertos del 1 al 200...\n")

    for port in range(1, 201):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(2)

            result = s.connect_ex((target, port))

            if result == 0:
                print(f"[+] Puerto {port} ABIERTO")

                try:
                    banner = s.recv(1024).decode().strip()
                    print(f"    Banner: {banner}")
                except:
                    print("    No se pudo capturar banner")

            s.close()

        except KeyboardInterrupt:
            print("\nEscaneo cancelado.")
            sys.exit()

        except socket.gaierror:
            print("No se pudo resolver el host.")
            sys.exit()

        except socket.error:
            print("Error de conexión.")
            sys.exit()


if __name__ == "__main__":
    target_ip = input("Ingresa la IP objetivo: ")
    scan_ports(target_ip)
