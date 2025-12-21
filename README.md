### Projeto desenvolvido para a disciplina de Algoritmos e Estruturas de Dados II, simulando o armazenamento e a manutenção de registros de alunos em arquivos binários (`.DAT`), organizados em blocos de tamanho fixo.

O sistema permite testar diferentes formas de organização de registros, analisar a ocupação dos blocos, o reaproveitamento de espaço livre e os ganhos obtidos com a reorganização física do arquivo.

---

## Funcionalidades

- Geração de registros fictícios de alunos para teste.

- Armazenamento dos dados em blocos com tamanho definido pelo usuário.

- Suporte a três modos de organização:
  - Registro de tamanho fixo  
  - Registro de tamanho variável contíguo  
  - Registro de tamanho variável espalhado  

- Inserção de novos registros com reaproveitamento de espaços livres.

- Exclusão lógica de registros, mantendo controle das áreas liberadas.

- Edição de registros, com realocação quando o novo tamanho excede o espaço disponível.

- Criação e manutenção do arquivo binário `alunos.dat`.

- Reorganização física do arquivo, eliminando fragmentação interna e externa, gerando o arquivo `alunos_reorg.dat`.

- Geração de estatísticas e relatório comparativo de eficiência antes e depois da reorganização, incluindo:
  - Número de blocos
  - Ocupação média
  - Eficiência total de armazenamento
  - Ganho percentual de eficiência
