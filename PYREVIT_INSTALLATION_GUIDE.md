# Guia de Instalação pyRevit - Point Cloud Importer

Este guia segue exatamente a documentação oficial do pyRevit para instalação de extensões.

## ✅ **Estrutura Correta Confirmada**

A estrutura agora segue exatamente o padrão do pyRevit:

```
ImportPointCloudRevit.extension/          # Pasta da Extensão
├── PointCloudTools.tab/                  # Aba Personalizada
│   ├── bundle.yaml                       # Define ordem dos painéis
│   ├── Import.panel/                     # Painel de Importação
│   │   ├── bundle.yaml                   # Define botões do painel
│   │   ├── ImportPointCloud.pushbutton/  # Botão de Importar
│   │   │   ├── bundle.yaml               # Propriedades do botão
│   │   │   └── script.py                 # Script Python
│   │   └── ManagePointClouds.pushbutton/ # Botão de Gerenciar
│   │       ├── bundle.yaml               # Propriedades do botão
│   │       └── script.py                 # Script Python
│   └── Display.panel/                    # Painel de Exibição
│       ├── bundle.yaml                   # Define botões do painel
│       └── DisplaySettings.pushbutton/   # Botão de Configurações
│           ├── bundle.yaml               # Propriedades do botão
│           └── script.py                 # Script Python
├── lib/                                  # Bibliotecas compartilhadas
└── resources/                            # Recursos (ícones, etc.)
```

## 🚀 **Instalação Passo a Passo**

### **Método 1: Usando pyRevit Settings (Recomendado)**

1. **Abra o Revit**

2. **Acesse pyRevit Settings**:
   - Clique na aba "pyRevit" na barra de ferramentas
   - Clique em "pyRevit Settings"

3. **Adicione o Caminho da Extensão**:
   - Na janela de configurações, procure por "Extensions Search Paths"
   - Clique em "Add Folder"
   - Navegue até a pasta onde está o `ImportPointCloudRevit.extension`
   - Selecione a pasta `ImportPointCloudRevit.extension`
   - Clique em "OK"

4. **Salve e Recarregue**:
   - Clique em "Save Settings"
   - Clique em "Reload pyRevit"

5. **Verifique a Instalação**:
   - Procure pela aba "Point Cloud Tools" na barra de ferramentas do Revit
   - Deve conter os painéis "Import" e "Display" com os botões

### **Método 2: Cópia Manual para Extensions**

1. **Localize o Diretório de Extensions**:
   - Abra o Explorador de Arquivos
   - Navegue para `%APPDATA%\pyRevit\Extensions`
   - Se a pasta não existir, crie-a

2. **Copie a Extensão**:
   - Copie a pasta `ImportPointCloudRevit.extension` para o diretório Extensions
   - Caminho final: `%APPDATA%\pyRevit\Extensions\ImportPointCloudRevit.extension`

3. **Reinicie o Revit**:
   - Feche completamente o Revit
   - Abra o Revit novamente
   - O pyRevit carregará automaticamente a nova extensão

## 📋 **Arquivos YAML Explicados**

### **PointCloudTools.tab/bundle.yaml**
```yaml
layout:
  - Import      # Nome do painel (sem .panel)
  - Display     # Nome do painel (sem .panel)
```
Define a ordem dos painéis na aba.

### **Import.panel/bundle.yaml**
```yaml
layout:
  - ImportPointCloud    # Nome do botão (sem .pushbutton)
  - ManagePointClouds   # Nome do botão (sem .pushbutton)
```
Define quais botões aparecem no painel Import.

### **ImportPointCloud.pushbutton/bundle.yaml**
```yaml
title: Import Point Cloud
tooltip: Import point cloud files (.e57, .las, .laz, .xyz, .pts) directly into Revit
author: Point Cloud Tools Team
min_revit_version: 2020
max_revit_version: 2025
context: zero-doc
```
Define as propriedades do botão Import Point Cloud.

## 🔧 **Solução de Problemas**

### **Aba não aparece**

1. **Verifique o Console do pyRevit**:
   - pyRevit → Settings → Console
   - Procure por mensagens de erro relacionadas ao ImportPointCloudRevit

2. **Verifique a Estrutura de Pastas**:
   - Certifique-se de que a pasta termina com `.extension`
   - Verifique se todos os arquivos `bundle.yaml` existem
   - Confirme que os scripts `script.py` estão nos lugares corretos

3. **Recarregue o pyRevit**:
   - pyRevit → Settings → Reload pyRevit

### **Botões não funcionam**

1. **Verifique o Console**:
   - Erros de Python aparecerão no console do pyRevit
   - Procure por erros de importação ou sintaxe

2. **Verifique Caminhos**:
   - Os scripts Python devem conseguir importar as bibliotecas da pasta `lib`

## 🎯 **Vantagens desta Estrutura**

1. **Compatibilidade**: Funciona em todas as versões do Revit (2020-2025)
2. **Facilidade de Manutenção**: Estrutura clara e organizada
3. **Implantação**: Pode ser colocada em servidor para acesso de equipe
4. **Atualizações**: pyRevit detecta mudanças automaticamente

## 📖 **Próximos Passos**

Após a instalação bem-sucedida:

1. **Teste a Importação**: Clique em "Import Point Cloud" e teste com um arquivo pequeno
2. **Verifique Logs**: Monitore o console do pyRevit para mensagens
3. **Configure Preferências**: Ajuste configurações conforme necessário

## 🆘 **Suporte**

Se encontrar problemas:

1. **Console do pyRevit**: Primeira fonte de informações sobre erros
2. **Estrutura de Arquivos**: Verifique se segue exatamente o padrão mostrado
3. **Documentação**: Consulte a documentação oficial do pyRevit
4. **Logs**: Verifique os arquivos de log na pasta temp do sistema
