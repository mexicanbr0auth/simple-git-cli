import os
import requests
import time
from rich.console import Console
from rich.panel import Panel
from dotenv import load_dotenv
load_dotenv()
console = Console()


class Main:
    def __init__(self):
        self.token = os.getenv("GITHUB_TOKEN", "")
        try:
            self.url = "https://api.github.com"
            self.headers = {
                    "Accept": "application/json",
                    "Authorization": f"Bearer {self.token}"

                    }
            self.test = requests.get(self.url + "/user", headers=self.headers)

            print(f"Status: {self.test.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"Error: {e}")
            return

    def  resposta(self, endpoint):
        headers = {
                "Accept": "application/json",
                "Accept-Language": "pt-BR",
                "Content-Type": "application/json",
                "Connection": "keep-alive",
                "User-Agent": "",
                "Authorization": f"Bearer {self.token}" 
                }
        response = requests.get(self.url + endpoint, headers=headers)
        return response
    def get_repos(self):
        response = self.resposta("/user/repos")
        if response.status_code == 200:
            repos = response.json()
            if isinstance(repos, list):
                for repo in repos:
                    print(f"📁 {repo['name']}")
            else:
                print("Resposta Inesperada:", repos)
        else:
            print("Erro:", response.status_code)
            print(response.json())






main = Main()
while True:
    console.print(Panel.fit(
    "[bold cyan]1[/] - View Repos\n"
    "[bold red]2[/] - Exit",
    title="📦 GitHub CLI",
    border_style="blue"
    ))
    select = console.input("[bold green]Function[/]: ")
    os.system("clear")
    if select == "1":
        main.get_repos()
        time.sleep(5)
        os.system("clear")
    elif select == "2":
        print("Bye")
        exit(0)
    else:
        print(f"Function {select}.Not Valid")
        time.sleep(2)
        os.system("clear")




        
