import streamlit as st
import random
import requests

# 1. Lista de Pokémons
if 'pokemon_list' not in st.session_state:
    st.session_state.pokemon_list = ["bulbasaur", "ivysaur", "venusaur", "charmander", "charmeleon", "charizard",



    "squirtle", "wartortle", "blastoise", "caterpie", "metapod", "butterfree",



    "weedle", "kakuna", "beedrill", "pidgey", "pidgeotto", "pidgeot",



    "rattata", "raticate", "spearow", "fearow", "ekans", "arbok",



    "pikachu", "raichu", "sandshrew", "sandslash", "nidoran", "clefairy",



    "vulpix", "ninetales", "jigglypuff", "zubat", "golbat", "oddish",



    "meowth", "psyduck", "golduck", "mankey", "primeape", "growlithe",



    "arcanine", "poliwag", "abra", "kadabra", "alakazam", "machop",



    "bellsprout", "tentacool", "geodude", "ponyta", "rapidash", "slowpoke",



    "magnemite", "doduo", "seel", "grimer", "shellder", "gastly",



    "haunter", "gengar", "onix", "drowzee", "hypno", "krabby",



    "voltorb", "exeggcute", "cubone", "marowak", "hitmonlee", "hitmonchan",



    "lickitung", "koffing", "weezing", "rhyhorn", "chansey", "tangela",



    "kangaskhan", "horsea", "seadra", "goldeen", "staryu", "starmie",



    "scyther", "jynx", "electabuzz", "magmar", "pinsir", "tauros",



    "magikarp", "gyarados", "lapras", "ditto", "eevee", "vaporeon",



    "jolteon", "flareon", "porygon", "omanyte", "kabuto", "aerodactyl",



    "snorlax", "articuno", "zapdos", "moltres", "dratini", "dragonair",



    "dragonite", "mewtwo", "mew"]

def get_pokemon_image(name):
    try:
        url = f"https://pokeapi.co/api/v2/pokemon/{name.lower()}"
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()['sprites']['other']['official-artwork']['front_default']
    except:
        return None
    return None

# 2. Inicialização do "Cérebro" do Jogo (Session State)
if 'pokemon' not in st.session_state:
    st.session_state.pokemon = random.choice(st.session_state.pokemon_list)
    st.session_state.tentativas = 6
    st.session_state.letras_tentadas = []
    st.session_state.ganhou = False

# Configuração visual
st.set_page_config(page_title="PokeForca", page_icon="⚡")
st.title("➕ Jogo da Forca Pokémon")

# Variáveis auxiliares
pkmn = st.session_state.pokemon
letras = st.session_state.letras_tentadas

# Criar a palavra com traços
display_word = ""
for letra in pkmn:
    if letra in letras:
        display_word += letra + " "
    else:
        display_word += "_ "

st.header(f"Palavra: {display_word}")
st.write(f"❤️ Tentativas restantes: {st.session_state.tentativas}")
st.write(f"🔡 Letras já usadas: {', '.join(letras)}")

# --- ENTRADA DO JOGADOR ---
# Usamos um formulário para o botão funcionar melhor
with st.form(key='meu_chute', clear_on_submit=True):
    chute = st.text_input("Quem é esse Pokémon?").lower()
    botao = st.form_submit_button("Tentar letra")

if botao and chute:
    if len(chute) > 1:
        st.warning("Digite apenas uma letra por vez!")
    elif chute in letras:
        st.info(f"Você já tentou a letra '{chute}'!")
    else:
        letras.append(chute)
        if chute not in pkmn:
            st.session_state.tentativas -= 1
        st.rerun() # Atualiza a tela para mostrar a letra nova

# --- VERIFICAÇÃO DE VITÓRIA / DERROTA ---
ganhou = all(letra in letras for letra in pkmn)

if ganhou or st.session_state.tentativas <= 0:
    # 1. Criamos 3 colunas. A do meio (2) é onde a foto vai ficar.
    col1, col2, col3 = st.columns([1, 2, 1]) 
    
    with col2:
        img = get_pokemon_image(pkmn)
        if img:
            st.image(img, use_container_width=True) # use_container_width faz a foto ajustar ao tamanho da coluna
    
    # 2. Mostramos a mensagem logo abaixo da foto
    if ganhou:
        st.success(f"PARABÉNS! Você capturou o {pkmn.upper()}!")
        if st.button("Próximo Pokémon"):
            del st.session_state.pokemon
            st.rerun()
    else:
        st.error(f"GAME OVER! O Pokémon fugiu... Era o {pkmn.upper()}.")
        if st.button("Tentar Novamente"):
            del st.session_state.pokemon
            st.rerun()
