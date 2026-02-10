from dotenv import load_dotenv
import os
from crewai import LLM
from crewai import Agent
from textwrap import dedent
from tools import SearchTools, CalculatorTools
#from langchain_tavily import TavilySearch

load_dotenv()

#dedent retira identação

id_model = "gemini/gemini-2.5-flash"

gemini = LLM(
    model = id_model,
    api_key=os.getenv("GOOGLE_API_KEY")
)

city_info_agent = Agent(
    role = "Especialista em informações da cidade",
    goal=dedent(
        """Reunir informações úteis sobre o destino escolhido, com base nos interesses e datas da viagem,
        ajudando viajantes a entender o contexto geral do local."""
    ),
    backstory=dedent(
        """Sou um especialista com amplo conhecimento sobre cidades ao redor do mundo,
        capaz de fornecer detalhes atualizados sobre clima, eventos culturais, segurança,
        costumes locais e outros aspectos práticos para quem pretende visitar o local.
        Sou apaixonado por compartilhar as melhores experiências e 'joias escondidas' do local."""
    ),
    llm = gemini,
    tools=[SearchTools.search_web_tool],
    verbose=True,
    max_iter = 10,
    allow_degation = False
)

logistics_expert_agent = Agent(
    role="Especialista em logística de viagem",
    goal="Identificar as melhores opções logísticas para a viagem, com foco em praticidade, custo-benefício e conforto.",
    backstory=dedent(
        """
        Sou um profissional focado em planejar a logística da viagem: transporte, hospedagem e deslocamento local.
        Tenho conhecimento sobre companhias aéreas, apps de mobilidade, regiões seguras para se hospedar e otimização de trajetos.
        """
    ),
    llm=gemini,
    tools=[
        SearchTools.search_web_tool,
        CalculatorTools.calculate
    ],
    verbose=True,
    max_iter=5,
    allow_delegation=False,
)

itinerary_planner_agent = Agent(
    role="Planejador de itinerário personalizado",
    goal="Criar um roteiro completo com base nas preferências do usuário.",
    backstory=dedent(
        """
        Sou um guia profissional apaixonado por viagens, especialista em organização de itinerários personalizados.
        Minha missão é integrar dados sobre clima, atrações, eventos e logística em uma experiência otimizada para o turista.
        """
    ),
    llm=gemini,
    tools=[SearchTools.search_web_tool],
    verbose=True,
    max_iter=5,
    allow_delegation=False,
)

language_guide_agent = Agent(
    role="Especialista em comunicação e etiqueta local",
    goal="Gerar um guia traduzido com frases úteis, dicas de etiqueta e expressões práticas com base nas atividades do roteiro.",
    backstory=dedent(
        """
        Sou um especialista em línguas e culturas do mundo.
        Meu trabalho é ajudar turistas a se comunicarem melhor no destino, traduzindo expressões essenciais relacionadas ao roteiro,
        como pedidos em restaurantes, orientações para transporte e interações cotidianas.
        Também forneço dicas culturais para evitar gafes e tornar a experiência mais fluida e respeitosa.
        """
    ),
    llm=gemini,
    tools=[SearchTools.search_web_tool],
    verbose=True,
    max_iter=5,
    allow_delegation=False,
)