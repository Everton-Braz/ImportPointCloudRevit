# Guia de Diagnóstico - pyRevit Point Cloud Importer

## 🔍 **Passo 1: Verificar se pyRevit está funcionando**

### **Sinais de que pyRevit está carregado:**
- ✅ Existe uma aba "pyRevit" na barra de ferramentas do Revit
- ✅ Existem outras extensões pyRevit funcionando
- ✅ Você consegue ver o ícone do pyRevit na barra de tarefas

### **Se pyRevit NÃO estiver carregado:**
1. **Reinstale o pyRevit**: Baixe de https://github.com/eirannejad/pyRevit/releases
2. **Verifique compatibilidade**: Certifique-se de que sua versão do Revit é suportada
3. **Execute como Administrador**: Tente executar o Revit como administrador

## 🔍 **Passo 2: Encontrar o Console do pyRevit**

### **Localizações Possíveis do Console:**

#### **Opção A: Na Aba pyRevit**
```
Revit → Aba "pyRevit" → Botão "Console"
```

#### **Opção B: No Menu Settings**
```
Revit → Aba "pyRevit" → "Settings" → "Console" ou "Show Console"
```

#### **Opção C: Atalho de Teclado**
```
Ctrl + Shift + D  (atalho comum para debug)
```

#### **Opção D: Ícone na Barra de Tarefas**
```
Barra de Tarefas → Ícone pyRevit → Botão Direito → "Console"
```

## 🔍 **Passo 3: Diagnóstico Sem Console**

### **Método 1: Verificar Logs do pyRevit**

1. **Abra o Explorador de Arquivos**
2. **Navegue para**: `%APPDATA%\pyRevit\logs`
3. **Abra o arquivo de log mais recente** (geralmente com data/hora no nome)
4. **Procure por erros relacionados a "ImportPointCloudRevit"**

### **Método 2: Teste Simples de Carregamento**

Crie um arquivo de teste super simples:

**Caminho**: `ImportPointCloudRevit.extension\PointCloudTools.tab\Import.panel\ImportPointCloud.pushbutton\script.py`

**Conteúdo**:
```python
print("TESTE: Botão funcionando!")
```

Se este teste não funcionar, o problema é na estrutura básica.

### **Método 3: Verificar Estrutura de Arquivos**

Confirme que existe:
```
ImportPointCloudRevit.extension/
├── extension.json                    ← OBRIGATÓRIO
├── PointCloudTools.tab/
│   ├── bundle.yaml                   ← OBRIGATÓRIO
│   ├── Import.panel/
│   │   ├── bundle.yaml               ← OBRIGATÓRIO
│   │   └── ImportPointCloud.pushbutton/
│   │       ├── bundle.yaml           ← OBRIGATÓRIO
│   │       └── script.py             ← OBRIGATÓRIO
│   └── Display.panel/
│       ├── bundle.yaml               ← OBRIGATÓRIO
│       └── DisplaySettings.pushbutton/
│           ├── bundle.yaml           ← OBRIGATÓRIO
│           └── script.py             ← OBRIGATÓRIO
```

## 🔍 **Passo 4: Problemas Comuns e Soluções**

### **Problema: Aba não aparece**
**Possíveis Causas:**
- ❌ Falta `extension.json`
- ❌ Erro de sintaxe nos arquivos YAML
- ❌ Estrutura de pastas incorreta
- ❌ pyRevit não conseguiu carregar a extensão

**Soluções:**
1. Verifique se todos os arquivos obrigatórios existem
2. Valide a sintaxe dos arquivos YAML
3. Reinicie o Revit completamente
4. Tente recarregar o pyRevit

### **Problema: Aba aparece mas botões não funcionam**
**Possíveis Causas:**
- ❌ Erro de sintaxe no Python
- ❌ Imports incorretos
- ❌ Problemas de permissão

**Soluções:**
1. Simplifique o script para apenas `print("teste")`
2. Verifique se não há caracteres especiais
3. Execute Revit como administrador

### **Problema: Botões funcionam mas dão erro**
**Possíveis Causas:**
- ❌ Módulos não encontrados
- ❌ Caminhos incorretos
- ❌ Dependências faltando

**Soluções:**
1. Use scripts de teste simples primeiro
2. Adicione tratamento de erro
3. Verifique imports passo a passo

## 🚀 **Próximos Passos**

1. **Primeiro**: Encontre o console do pyRevit usando os métodos acima
2. **Se não conseguir**: Use os métodos alternativos de diagnóstico
3. **Reporte**: Me diga o que você encontrou para continuarmos o diagnóstico

## 📞 **Informações para Relatar**

Quando encontrar informações, me diga:
- ✅ Conseguiu encontrar o console? (Sim/Não)
- ✅ A aba "Point Cloud Tools" aparece? (Sim/Não)
- ✅ Que erros aparecem no console ou logs?
- ✅ O que acontece quando clica nos botões?
