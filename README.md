# Sistema Bancário Simples v1.1

Um sistema bancário desenvolvido em **Python** com objetivo de consolidar fundamentos da linguagem e boas práticas de programação.  

## Objetivo
Este projeto foi desenvolvido para **praticar conceitos de Python**, como:
- Estruturas de dados (dicionários e listas)
- Estruturas de repetição
- Funções e escopo de variáveis
- Manipulação de strings e números
- Organização de código e boas práticas

---

## Autor
- **Nome:** Luiz Carlos Machado  

---

## Funcionalidades
Cadastro de clientes (com validação de CPF)  
Cada cliente pode ter **uma ou mais contas**  
Número da conta é sequencial, começando em `001`  
Depósitos em valores positivos  
Saques com regras:  
   - Até **3 saques por dia**  
   - Limite de **R$ 500,00 por saque**  
   - Não permite saldo negativo 
    
Geração de **extrato detalhado**, com registro de data e hora  
Listagem de clientes e suas contas  
Menu interativo no terminal  

---

## Estrutura de uma Conta
Cada conta é composta por:  
- **Agência**  
- **Número da Conta**  
- **Saldo**  
- **Extrato** (lista de operações com data/hora)  
- **Quantidade de saques diários**  

---

## Regras do Sistema
- Não é permitido cadastrar dois clientes com o mesmo **CPF**.  
- O número da conta é **único e sequencial**.  
- Cada cliente pode ter várias contas, mas cada conta só pertence a **um cliente**.  
- Apenas valores positivos podem ser depositados.  
- O saldo nunca pode ser negativo.  


## Menu Principal
Ao rodar o programa, você terá as seguintes opções:

```
 ____________________
|________Menu________|
|                    |
|[a] Abrir conta     |
|[d] Depositar       |
|[s] Sacar           |
|[e] Extrato         |
|[l] Listar clientes |
|[q] Sair            |
|____________________|
```

---

## Tecnologias Utilizadas
- **Python 3**
- **Módulos padrão**: `datetime`, `os`

---

## Próximos Passos (v2.0)
- [ ] Implementar autenticação de usuários  
- [ ] Salvar dados em arquivo (persistência)  
- [ ] Melhorar a validação de CPF com cálculo de dígitos verificadores  
- [ ] Criar interface gráfica ou versão web  

---

## Licença
Este projeto é de uso **educacional** e não deve ser usado em produção real.  
