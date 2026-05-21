import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora"
    
    # 1. Primeiro criamos as caixas de texto e o texto do resultado
    numero1 = ft.TextField(label="Primeiro número")
    numero2 = ft.TextField(label="Segundo número")
    resultado = ft.Text("Resultado:")
    
    # 2. Criamos o Dropdown de operações (repare no 'options' correto)
    operacoes = ft.Dropdown(
        label="Escolha a Operação",
        options=[
            ft.dropdown.Option("+"),
            ft.dropdown.Option("-"),
            ft.dropdown.Option("*"),
            ft.dropdown.Option("/"),
        ]
    )
    
    # 3. Criamos a função que vai fazer a conta quando o botão for clicado
    def calcular(e):
        try:
            # Pegamos os valores das caixas numero1 e numero2
            n1 = float(numero1.value)
            n2 = float(numero2.value)
            op = operacoes.value
            
            if op == "+":
                res = n1 + n2
            elif op == "-":
                res = n1 - n2
            elif op == "*":
                res = n1 * n2
            elif op == "/":
                res = n1 / n2 if n2 != 0 else "Erro: Divisão por zero"
            else:
                res = "Selecione uma operação"
                
            resultado.value = f"Resultado: {res}"
        except ValueError:
            resultado.value = "Por favor, digite números válidos."
            
        page.update() # Atualiza a tela

    # 4. Criamos um botão para o usuário poder clicar e calcular
    botao = ft.ElevatedButton("Calcular", on_click=calcular)

    # 5. Adicionamos todos os elementos visualmente na página
    page.add(numero1, numero2, operacoes, botao, resultado)

# Executa o aplicativo
ft.app(target=main)