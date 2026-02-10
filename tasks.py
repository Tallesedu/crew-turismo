from textwrap import dedent
from dotenv import load_dotenv
import os
from crewai import LLM
from crewai import Task
from agents import city_info_agent, itinerary_planner_agent, logistics_expert_agent, language_guide_agent


load_dotenv()

id_model = "gemini/gemini-2.5-flash"

gemini = LLM(
    model = id_model,
    api_key=os.getenv("GOOGLE_API_KEY")
)


def city_info_task(agent, from_city, destination_city, interests, date_from, date_to):
    return Task(
        description=dedent(
            f"""
            Levantar informações detalhadas sobre a cidade e coletar dados úteis sobre clima, segurança e costumes locais.
            Identificar marcos culturais, pontos históricos, locais de entretenimento, experiências gastronômicas e quaisquer atividades que se alinhem às preferências do usuário.
            Também destacar eventos e festivais sazonais que podem ser de interesse durante a visita do viajante.
            Use as ferramentas disponíveis para buscar fontes atualizadas e confiáveis.

            Viajando de: {from_city}
            Para: {destination_city}
            Interesses do viajante: {interests}
            Chegada: {date_from}
            Partida: {date_to}

            Seja criterioso, como se estivesse ajudando alguém a ter uma experiência inesquecível.
            """
        ),
        expected_output=dedent(
            f"""
            Um guia detalhado (em formato markdown) em português que inclui:
            - Resumo da cidade e sua cultura;
            - Uma lista selecionada de lugares recomendados para visitar e eventos (se houver);
            - Um detalhamento das despesas diárias, como custos médios com alimentação;
            - Recomendações de segurança;
            - Dicas de costumes locais;
            """
        ),
        agent=agent,
        output_file='relatorio_local.md',
    )

def plan_logistics_task(context, agent, destination_city, interests, date_from, date_to):
    return Task(
        description=dedent(
            f"""
            Planejar a logística da viagem.
            Identificar as melhores opções de hospedagem, voos e transporte local considerando:

            Destino: {destination_city}
            Data de chegada: {date_from}
            Data de partida: {date_to}
            Interesses: {interests}

            Avalie preço, localização, conveniência e segurança.
            """
        ),
        expected_output=dedent(
            f"""
            Relatório em português (em formato markdown):
            - Sugestão de hospedagens, preferencialmente com localização estratégica;
            - Opções de voos ou meios de transporte para chegada/partida;
            - Sugestões de deslocamento dentro da cidade;
            - Estimativas de custo para cada item;
            """
        ),
        context=context,
        agent=agent,
        output_file='relatorio_logistica.md',
    )

def build_itinerary_task(context, agent, destination_city, interests, date_from, date_to):
    return Task(
        description=dedent(
            f"""
            Esta tarefa sintetiza todas as informações para criar o roteiro final da viagem.
            Com base nas informações dos outros agentes, desenvolva um itinerário detalhado.
            Cada dia deve conter atividades, clima, transporte, refeições e estimativa de gastos.

            Destino: {destination_city}
            Interesses: {interests}
            Data de chegada: {date_from}
            Data de partida: {date_to}
            """
        ),
        expected_output=dedent("""
        Documento em português que inclui (em formato markdown):
        - Boas vindas e apresentação da cidade em até 2 parágrafos.
        - Programação diária com sugestões de horários e atividades
        - Atrações distribuídas por região e logística
        - Clima previsto, sugestões de transporte e alimentação
        - Eventos e festivais sazonais (se houver)
        - Estimativa de gastos por dia, custo médio das despesas diárias e pontos turísticos.
        - Visão geral dos destaques da cidade com base nas recomendações do guia.
        - Outras dicas e informações adicionais para uma viagem e estadia tranquila.
        """),
        context=context,
        agent=agent,
        output_file='roteiro_viagem.md',
    )

def language_guide_task(context, agent, destination_city):
    return Task(
        description=dedent(
            f"""
            Com base no destino ({destination_city}) e nas atividades previstas no roteiro, monte um guia traduzido com frases úteis e dicas culturais.
            Deve ser no idioma falado nesse local (ou também em inglês, caso seja uma língua aceitável para ser usada por turistas nesse local).

            Inclua expressões comuns para situações que podem ser úteis, como:
            - Interações em restaurantes (como fazer pedidos, pagar a conta, pedir recomendações);
            - Deslocamento (perguntar por rotas, chamar transporte, entender sinalização);
            - Situações cotidianas (compras, pedidos de ajuda, saudações e agradecimentos);
            - Dicas de etiqueta local que o turista deve saber (gestos, hábitos, regras sociais).

            Use linguagem clara e educativa.

            Considere o seguinte roteiro de viagem:
            '{context}'
            """
        ),
        expected_output=dedent(
            """
            Um mini-guia em português contendo:
            - Lista de frases traduzidas organizadas por situação (restaurantes, transporte, compras, etc.);
            - Dicas de etiqueta e costumes locais;
            - Sugestões de como pronunciar corretamente (quando aplicável);
            - Recomendações práticas para comunicação eficaz no destino.
            """
        ),
        agent=agent,
        output_file='guia_comunicacao.md',
    )

from_city = "São Paulo"
destination_city = "Malmo"
date_from = "23 de novembro de 2025" 
date_to = "30 de novembro de 2025"
interests = "arte, tecnologia, vinhos, arquitetura"

city_info = city_info_task(
  city_info_agent,
  from_city,
  destination_city,
  interests,
  date_from,
  date_to
)

plan_logistics = plan_logistics_task(
  [city_info],
  logistics_expert_agent,
  destination_city,
  interests,
  date_from,
  date_to
)


build_itinerary = build_itinerary_task(
  [city_info, plan_logistics],
  itinerary_planner_agent,
  destination_city,
  interests,
  date_from,
  date_to,
)

language_guide = language_guide_task(
  [build_itinerary],
  language_guide_agent,
  destination_city,
)