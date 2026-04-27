# Cofisht — Sistema de Gestão de Stock de Consumíveis

## Como Instalar e Correr

### Requisitos
- Python 3.8+
- pip

### Instalação

```bash
# 1. Instalar dependências
pip install flask

# 2. Entrar na pasta
cd cofisht

# 3. Correr o servidor
python app.py
```

### Aceder à aplicação
Abrir o browser em: **http://localhost:5050**

---

## Funcionalidades

### Aba Enfermeiros / Médicos
- Selecionar produtos utilizados com um clique
- Ajustar quantidades com botões + / −
- Registar utilização com um botão
- **Pop-up automático** quando um produto fica abaixo do stock mínimo

### Aba Gestão CEO
- **Dashboard** com valor total em stock, gastos semanais, custo de compra previsto e produtos em falta
- **Previsão Próxima Semana**: calcula automaticamente o que precisa de comprar com base no uso da semana anterior e os custos totais
- **Stock Atual**: ver todos os produtos, estado (verde/vermelho), e repor stock manualmente
- **Histórico**: registo completo de todos os produtos utilizados

---

## Estrutura do Projeto
```
cofisht/
├── app.py              # Servidor Flask + API
├── templates/
│   └── index.html      # Interface web completa
├── stock_data.json     # Base de dados (criada automaticamente)
└── README.md
```

## Personalizar Preços / Stock Mínimo
Editar o array `PRODUCTS` no ficheiro `app.py` — cada produto tem:
- `price`: preço por unidade/caixa/rolo
- `min_stock`: quantidade mínima antes de disparar o alerta
