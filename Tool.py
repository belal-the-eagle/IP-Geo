import ipaddress
import requests 
import os 
from colorama import Fore , Style
from rich.table import Table
from rich.console import Console
# Your Token from [ipinfo.io]
token = "6aac72247cb9e4"
# banner 
def banner():
    os.system("clear")
    ban="""
██╗██████╗        ██████╗ ███████╗ ██████╗ 
██║██╔══██╗      ██╔════╝ ██╔════╝██╔═══██╗
██║██████╔╝█████╗██║  ███╗█████╗  ██║   ██║
██║██╔═══╝ ╚════╝██║   ██║██╔══╝  ██║   ██║
██║██║           ╚██████╔╝███████╗╚██████╔╝
╚═╝╚═╝            ╚═════╝ ╚══════╝ ╚═════╝ 
                                           """
    print(f"{Fore.LIGHTRED_EX}{ban}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}    IP-GEO | Develpoped By : belal-the-eagle | Basic Location Detecion [IP --> Loaction]{Style.RESET_ALL}")
    print("")
# check ip private or puplic
def check_ip(ip):
    ip = ipaddress.ip_address(ip)
    if ip.is_private:
       print(f"{Fore.RED}Sorry bro , this is private ip")
    elif ip.is_global:
        print(f"Starting Locating Target IP...{ip}")
        locate(ip)
    else:
        print("Error , Use Puplic-IP")    
# locate
def locate(ip):
    console = Console()
    url = f"https://ipinfo.io/{ip}/json"
    table = Table(title="[bold yellow]Scan Information[/bold yellow]")
    table.add_column("IP",style="cyan",justify="center")
    table.add_column("City",style="red",justify="center")
    table.add_column("ISP",style="green",justify="center")
    table.add_column("Country",style="magenta",justify="center")
    table.add_column("Location",style="yellow",justify="center")
    table.add_column("Google-Maps",style="bold",justify="center")
    params = {"token":token}
    try:
       response = requests.get(url,params=params,timeout=5)
       data = response.json()
       city = data.get("city","unknown") 
       org = data.get("org","unknown")
       country = data.get("country","unknown")
       loc = data.get("loc","unknown")
       if loc and loc != "unknown":
          loc_url = f"https://www.google.com/maps?q={loc}"
       else:
          loc_url = "???"
       table.add_row(str(ip),city,org,country,loc,loc_url)   
    except requests.RequestException as e:
         print(f"{Fore.RED}Connection error: {e}{Style.RESET_ALL}")
         return 
    console.print(table)          
# main
if __name__=="__main__":
   banner()
   ip = input(f"{Fore.CYAN}Enter Target IP :{Style.RESET_ALL}")
   print("")
   check_ip(ip)
