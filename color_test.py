from colorama import Fore, Style
#punane --> energiline
#roosa --> romantik
#roheline --> rahulik
#sinine --> keskendunud
#muud --> imeine ükssarvik

color = input("Sisesta oma lemmikvärv: ").lower()

# if color == "punane":
#     print("Sa oled energiline inimene")
# elif color == "roosa":
#     print("Sa oled romantik inimene")
# elif color == "roheline":
#     print("Sa oled rahulik inimene")
# elif color == "sinine":
#     print("Sa oled keskendunud inimene")
# else:
#     print("Sa oled imeine ükssarvik")


match color:
    case "punane":
        print(f"{Fore.RED}Sa oled energiline inimene{Style.RESET_ALL}")
    case "roosa":
        print(f"{Fore.MAGENTA}Sa oled romantik inimene{Style.RESET_ALL}")
    case "roheline":
        print(f"{Fore.GREEN}Sa oled rahulik inimene{Style.RESET_ALL}")
    case "sinine":
        print(f"{Fore.BLUE}Sa oled keskendunud inimene{Style.RESET_ALL}")
    case _:
        print(f"{Fore.YELLOW}Sa oled imeine ükssarvik{Style.RESET_ALL}")
