#!/bin/bash
# Script para rodar os testes de validação de API key
# Uso: ./run_tests.sh

# Cores para output
GREEN='\033[0;32m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}==========================================${NC}"
echo -e "${BLUE}  TDD - Testes validate_api_key${NC}"
echo -e "${BLUE}==========================================${NC}"
echo ""

# Configurar ambiente
export PYTHONPATH="/home/jhon/Documentos/Teste de Software/langflow/src/backend/base"
cd "/home/jhon/Documentos/Teste de Software/langflow"

echo -e "${BLUE}Rodando todos os 7 testes...${NC}"
echo ""

# Rodar os testes
venv/bin/python -m pytest \
  src/backend/tests/unit/services/auth/test_validate_api_key.py \
  -v \
  --tb=short

# Verificar resultado
if [ $? -eq 0 ]; then
  echo ""
  echo -e "${GREEN}✅ TODOS OS TESTES PASSARAM!${NC}"
else
  echo ""
  echo -e "${RED}❌ ALGUNS TESTES FALHARAM${NC}"
fi

echo ""
echo -e "${BLUE}==========================================${NC}"
