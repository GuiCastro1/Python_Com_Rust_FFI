# API Python usando Rust via FFI

> API de análise e processamento de grandes volumes de dados com foco em performance, benchmarking e arquitetura backend moderna.

---

## 📌 Sobre o Projeto

Este projeto foi criado como um laboratório de engenharia de performance para explorar diferentes estratégias de processamento de dados em APIs backend.

A aplicação recebe arquivos JSON contendo milhares de usuários e executa análises otimizadas em memória através de múltiplas engines de processamento.

O principal objetivo é comparar desempenho, consumo de memória e arquitetura entre diferentes abordagens:

- Python Nativo
- orjson / msgspec
- Polars
- Rust via FFI (PyO3)

---

## 🎯 Objetivos

- Construir uma API performática
- Estudar processamento em memória
- Explorar profiling e benchmark
- Comparar engines de processamento
- Integrar Python com Rust usando FFI
- Aprender Docker, Linux e NGINX
- Desenvolver arquitetura modular e escalável

---

# 🧠 Tecnologias

## Backend
- FastAPI
- Uvicorn

## Processamento
- Python Nativo
- orjson
- msgspec
- Polars
- Rust + PyO3

## Infraestrutura
- Docker
- NGINX
- Linux

## Benchmark & Profiling
- py-spy
- cProfile
- wrk

---
# 🏗️ Arquitetura

O projeto utiliza uma arquitetura modular baseada em:

Router → Service → Engine

---
# 📂 Estrutura do Projeto
app/
├── routers/
├── services/
├── engines/
├── storage/
├── benchmarks/
├── middleware/
└── core/

___
# 🚀 Endpoints

|Método|Endpoint|Descrição|
|---|---|---|
|POST|`/users`|Importa usuários|
|GET|`/superusers`|Usuários com score >= 900|
|GET|`/top-countries`|Top países por superusuários|
|GET|`/team-insights`|Insights por equipe|
|GET|`/active-users-per-day`|Logins por data|
|GET|`/evaluation`|Benchmark automático|

---

# 📊 Benchmark

O projeto possui diferentes engines de processamento para comparação de:

- Tempo de resposta
- Uso de memória
- Eficiência de processamento
- Overhead de serialização
- Escalabilidade

---

# 🔥 Conceitos Explorados

- Processamento de dados em memória
- Estruturas de dados eficientes
- APIs performáticas
- Profiling
- Benchmark
- Cache
- Serialização
- FFI (Foreign Function Interface)
- Integração Python + Rust
- Deploy Linux
- Dockerização
- Reverse Proxy com NGINX

---

# 🛣️ Roadmap

- [x]  Estrutura inicial da API
- [ ]  Engine Python Nativa
- [ ]  Engine orjson/msgspec
- [ ]  Engine Polars
- [ ]  Integração Rust via FFI
- [ ]  Sistema de benchmark
- [ ]  Dockerização
- [ ]  Deploy Linux
- [ ]  Configuração NGINX

---

# 🎥 Inspiração

Este projeto foi inspirado em desafios de engenharia backend focados em performance, processamento de dados e arquitetura moderna.

Vídeo de inspiração:  
[# UMA API PARA ANALISAR DADOS DE 100 MIL USUÁRIOS - 1 sênior vs. 3 júniors](https://youtu.be/AFtRYXJVO-4?si=0fCloqYjDBBwxdst)