# 📸 Screenshots e Códigos - TDD validate_api_key

## 📁 Estrutura dos Arquivos

Este diretório contém os códigos de cada fase do TDD para facilitar a documentação.

---

## 🔴 CICLO 1: Chave Não Vazia

### Arquivos:
- `ciclo1_tests.py` - Testes CT01 e CT02
- `ciclo1_green_code.py` - Implementação mínima (Green Phase)
- `ciclo1_refactor_code.py` - Código refatorado (Refactor Phase)

### Screenshots necessários:
1. **ciclo1_red_phase.png** - Terminal mostrando testes FALHANDO
   - Erro: `ImportError: cannot import name 'validate_api_key'`
   
2. **ciclo1_green_phase.png** - Terminal mostrando:
   - ✓ test_ct01_api_key_is_none PASSED
   - ✓ test_ct02_api_key_is_empty_string PASSED
   - 2 passed
   - Mostrar também o arquivo `ciclo1_green_code.py` no editor

3. **ciclo1_refactor_phase.png** - Terminal mostrando:
   - ✓ test_ct01_api_key_is_none PASSED
   - ✓ test_ct02_api_key_is_empty_string PASSED
   - 2 passed
   - Mostrar também o arquivo `ciclo1_refactor_code.py` no editor

---

## 🔴 CICLO 2: Comprimento Mínimo

### Screenshots necessários:
4. **ciclo2_red_phase.png** - Terminal mostrando:
   - ✓ test_ct01_api_key_is_none PASSED
   - ✓ test_ct02_api_key_is_empty_string PASSED
   - ✗ test_ct03_api_key_length_below_minimum FAILED
   - ✓ test_ct04_api_key_length_exactly_minimum PASSED
   - ✓ test_ct05_api_key_length_above_minimum PASSED
   - 1 failed, 4 passed
   - Mostrar também os testes do Ciclo 2 no editor

5. **ciclo2_green_phase.png** - Terminal mostrando todos os 5 testes PASSANDO
   - Mostrar também o código com a validação de comprimento

6. **ciclo2_refactor_phase.png** - Terminal mostrando todos os 5 testes PASSANDO
   - Mostrar também o código refatorado

---

## 🔴 CICLO 3: Formato Hexadecimal

### Screenshots necessários:
7. **ciclo3_red_phase.png** - Novos testes falhando
8. **ciclo3_green_phase.png** - Todos os 7 testes passando
9. **ciclo3_refactor_phase.png** - Versão final refatorada com 7 testes passando

---

## 🎯 Comandos Úteis

### Rodar testes:
```bash
cd "/home/jhon/Documentos/Teste de Software/langflow"
PYTHONPATH="/home/jhon/Documentos/Teste de Software/langflow/src/backend/base" \
venv/bin/python -m pytest src/backend/tests/unit/services/auth/test_validate_api_key.py -v
```

### Arquivo real de implementação:
```
src/backend/base/langflow/services/auth/utils.py
```

### Arquivo real de testes:
```
src/backend/tests/unit/services/auth/test_validate_api_key.py
```

---

## 📝 Dicas para Screenshots

1. **Mostrar dois painéis lado a lado no VS Code:**
   - Código no painel esquerdo
   - Terminal no painel direito/inferior

2. **Capturar:**
   - Todo o terminal com a saída dos testes
   - O código relevante visível no editor

3. **Nomear corretamente:**
   - Use os nomes exatos listados acima
   - Facilitará a organização no relatório

---

Criado em: 21/11/2025
Projeto: Langflow - TDD validate_api_key
Aluno: [Seu Nome]
