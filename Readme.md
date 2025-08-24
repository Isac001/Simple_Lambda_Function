# Tutorial: Criando e Testando uma Função Lambda Simples

Este guia prático mostra como criar uma função AWS Lambda em Python, inserir seu código e testá-la diretamente no console, antes de conectá-la a um serviço como o S3.

---

# Parte 1: Criando a Função e Evento de Teste

### Passo 1: Criar a Função Lambda

1.  Acesse o **Console de Gerenciamento da AWS** e procure por **"Lambda"**.
2.  No painel do Lambda, clique em **"Create function"**.
3.  Selecione a opção **"Author from scratch"**.
4.  Em **Basic information**, defina o **Function name** como `LogS3Files` e escolha **`Python 3.12`** como **Runtime**.
5.  Clique em **"Create function"** na parte inferior da tela.

---

### Passo 2: Inserir o Código da Função

1.  Após a criação, você será direcionado para a página da sua função.
2.  Role para baixo até a seção **"Code source"**.
3.  No editor de código, apague o conteúdo do arquivo `lambda_function.py` dentro do arquivo `code_files` e cole o código do arquivo chamado `lambda_function.py`.

### Passo 3: Criar e Executar o Evento de Teste

1.  Acesse sua função Lambda no Console da AWS.
2.  No topo da página, clique no botão **"Testar"**.
3.  Uma janela de configuração de evento de teste será aberta.
4.  Em **Nome do evento**, digite um nome para seu teste, como `TestS3Upload`.
5.  Em **Modelo**, selecione a opção **`s3-put`**. Isso preencherá o campo **JSON do evento** com um código de exemplo.
6.  Substitua o código de exemplo no campo **JSON do evento** com o conteúdo do seu arquivo de teste.
7.  Clique no botão **"Testar"** para executar sua função. Os resultados e os logs gerados aparecerão na tela logo abaixo.

# Parte 2: Anexando a Função a um Bucket S3

Agora que sua função Lambda está criada e testada, o próximo passo é conectá-la a um bucket S3. Você fará isso configurando um **gatilho** (ou *trigger*) que dirá ao S3 para chamar sua função sempre que um novo arquivo for adicionado.

---

### Passo 1: Adicionar o Gatilho no Lambda

1.  Acesse sua função Lambda no Console da AWS.
2.  Na seção **"Function overview"** (Visão geral da função), clique no botão **"+ Add trigger"** (Adicionar gatilho).

---

### Passo 2: Configurar o Gatilho do S3

1.  No menu suspenso **"Source"**, selecione **"S3"**.
2.  Em **"Bucket"**, selecione o nome de um bucket S3 disponível, caso não tenha, crie um.
3.  Em **"Event types"**, selecione **"All object create events"**. Isso garante que a função será executada para qualquer novo arquivo adicionado.
4.  Marque a caixa de seleção **"I acknowledge..."** para confirmar que você entende a configuração.
5.  Clique no botão **"Add"**.

---

### Passo 3: Testar a Conexão

Sua função agora está configurada para ser disparada por eventos do S3. Para testar:

1.  Acesse o seu bucket S3 no console da AWS.
2.  Faça o upload de qualquer arquivo.
3.  Vá para a sua função Lambda, clique na aba **"Monitor"** e depois em **"View CloudWatch logs"**.
4.  No CloudWatch, você deverá ver um novo log com o nome e o tamanho do arquivo que você acabou de carregar, confirmando que a conexão funcionou perfeitamente.

# FIM