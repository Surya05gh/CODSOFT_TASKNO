
import streamlit as st

st.set_page_config(
    page_title="GamerNextDoor",
    page_icon="🎮",
    layout="wide"
)

games = {
    "Red Dead Redemption 2": ["Action", "Open World", "Adventure", "Story Rich"],
    "GTA V": ["Action", "Open World", "Adventure"],
    "The Witcher 3": ["RPG", "Open World", "Adventure"],
    "Mafia Definitive Edition": ["Action", "Adventure", "Story Rich", "Noir"],
    "Far Cry 4": ["FPS", "Open World", "Action"],
    "Dying Light": ["Horror", "Open World", "Action" , "Parkour"],
    "Tomb Raider": ["Action", "Adventure", "Puzzle"],
    "Life is Strange": ["Story Rich", "Choices Matter", "Drama"],
    "Sniper Elite 4": ["FPS", "Stealth", "Action"],
    "Batman Arkham Knight": ["Action", "Superhero", "Stealth"],
    "Metro Exodus": ["FPS", "Horror", "Post-apocalyptic"],
    "Sleeping Dogs": ["Action", "Open World", "Martial-arts"],
    "Outlast": ["Horror", "Survival", "Atmospheric"],
    "Dishonored": ["Action", "Stealth", "First person"],
    "The Last of Us": ["Action", "Story Rich", "Survival","Adventure"],
    "Skyrim": ["RPG", "Open World", "Adventure"],
    "Yakuza Kiwami": ["Action", "Story Rich", "Beat-em-up"],
    "Wolfenstein The Old Blood": ["FPS", "Action", "Alternate history"],
    "Max Payne 3": ["Action", "TPS", "Story Rich","Bullet time"],
    "Saints Row 2": ["Action", "Open World", "Sandbox", "Chaos"],
    "Control": ["Action", "Female protagonist", "Supernatural"],
    "A Plague Tale Innocence": ["Story Rich", "Adventure", "Stealth"],
    "Hitman World of Assassination": ["Stealth", "Action", "Sandbox"],
    "Resident Evil 2": ["Horror", "Survival", "Action"]
}


game_details = {
    "Red Dead Redemption 2": {
        "description": "Experience an emotional Wild West adventure as Arthur Morgan and the Van der Linde gang.",
        "price": "₹2000"
    },
    "GTA V": {
        "description": "Explore Los Santos, complete exciting missions and experience a crime-filled open world.",
        "price": "₹1000"
    },
    "The Witcher 3": {
        "description": "Play as Geralt of Rivia, a monster hunter searching for his missing adopted daughter.",
        "price": "₹1500"
    },
    "Mafia Definitive Edition": {
        "description": "Experience a cinematic gangster story set in the fictional city of Lost Heaven.",
        "price": "₹950"
    },
    "Far Cry 4": {
        "description": "Fight your way through the mountains of Kyrat in this action-packed open-world shooter.",
        "price": "₹850"
    },
    "Dying Light": {
        "description": "Survive a zombie outbreak using parkour, combat and exploration in Harran.",
        "price": "₹750"
    },
    "Tomb Raider": {
        "description": "Follow Lara Croft's journey as she fights to survive on a mysterious island.",
        "price": "₹750"
    },
    "Life is Strange": {
        "description": "Discover a story-driven adventure where Max can rewind time and change decisions.",
        "price": "₹650"
    },
    "Sniper Elite 4": {
        "description": "Become a skilled sniper and take on challenging missions during World War II.",
        "price": "₹550"
    },
    "Batman Arkham Knight": {
        "description": "Step into Batman's shoes and fight criminals across a dangerous prison city.",
        "price": "₹800"
    },
    "Metro Exodus": {
        "description": "Travel across a post-apocalyptic Russia in a story-driven first-person shooter.",
        "price": "₹750"
    },
    "Sleeping Dogs": {
        "description": "Play as an undercover cop infiltrating dangerous criminal gangs in Hong Kong.",
        "price": "₹600"
    },
    "Outlast": {
        "description": "Investigate a disturbing asylum where survival depends on hiding and escaping.",
        "price": "500"
    },
    "Dishonored": {
        "description": "Use stealth, supernatural abilities and creative combat to complete assassination missions.",
        "price": "500"
    },
    "The Last of Us": {
        "description": "Join Joel and Ellie on an emotional journey through a world devastated by infection.",
        "price": "₹1800"
    },
    "Skyrim": {
        "description": "Explore a massive fantasy world filled with dragons, quests and adventures.",
        "price": "₹950"
    },
    "Yakuza Kiwami": {
        "description": "Experience a dramatic crime story filled with intense fights in the streets of Kamurocho.",
        "price": "₹1300"
    },
    "Wolfenstein The Old Blood": {
        "description": "Fight against Nazi forces in an action-packed alternate-history shooter.",
        "price": "₹700"
    },
    "Max Payne 3": {
        "description": "Follow Max Payne through a dark crime story featuring intense gunfights and bullet time.",
        "price": "₹900"
    },
    "Saints Row 2": {
        "description": "Build your gang's power in a chaotic open world full of missions and activities.",
        "price": "₹450"
    },
    "Control": {
        "description": "Explore a mysterious government building and uncover supernatural secrets as Jesse Faden.",
        "price": "₹700"
    },
    "A Plague Tale Innocence": {
        "description": "Help Amicia and Hugo survive a dangerous medieval world filled with soldiers and rats.",
        "price": "₹800"
    },
    "Hitman World of Assassination": {
        "description": "Become Agent 47 and complete assassination missions using disguises and creative strategies.",
        "price": "₹1000"
    },
    "Resident Evil 2": {
        "description": "Survive a terrifying zombie outbreak in Raccoon City as Leon or Claire.",
        "price": "₹900"
    }
}


def recommend_games(selected_game):
    selected_genres = games[selected_game]
    recommendations = []

    for name, genres in games.items():
        if name != selected_game:
            score = len(set(selected_genres) & set(genres))

            if score > 0:
                recommendations.append((name, score))

    recommendations.sort(key=lambda x: x[1], reverse=True)

    return recommendations[:5]


st.title("🎮 GamerNextDoor")
st.subheader("Find your next favourite game!")

st.write("Discover games based on your interests.")



game = st.text_input("Enter a game you like:")

if st.button("Find My Games"):

    if not game.strip():
        st.warning("Please enter a game name.")

    else:
        selected_game = None

        for name in games:
            if name.lower() == game.strip().lower():
                selected_game = name
                break

        if selected_game is None:
            st.info("🚧 Coming Soon! This game is not in our collection yet.")

        else:
            results = recommend_games(selected_game)

            st.subheader("Recommended Games For You")

            if results:
                columns = st.columns(3)

                for i, (name, score) in enumerate(results):
                    matching_genres = [
                        genre for genre in games[selected_game]
                        if genre in games[name]
                    ]

                    with columns[i % 3]:
                        with st.container(border=True):
                            st.markdown("### 🎮 " + name)
                            st.write(game_details[name]["description"])
                            st.caption("Matching genres: " + ", ".join(matching_genres))
                            st.write("Price: " + game_details[name]["price"])

            else:
                st.info("No similar games found in our collection.")

st.divider()

st.subheader("Explore Games By Genre")

all_genres = sorted(set(
    genre
    for genres in games.values()
    for genre in genres
))

selected_genre = st.selectbox(
    "Choose your favourite genre:",
    all_genres
)

if st.button("Show Games"):
    found_games = []

    for name, genres in games.items():
        if selected_genre in genres:
            found_games.append(name)

    st.write("Games in", selected_genre, ":")

    for name in found_games:
        st.write("🎮", name)


st.divider()

st.subheader("Explore Our Game Collection")
st.write("Browse our collection of 24 popular games.")

columns = st.columns(3)


for i, (name, genres) in enumerate(games.items()):
    with columns[i % 3]:
        with st.container(border=True):
            st.markdown("### 🎮 " + name)
            st.write(game_details[name]["description"])
            st.caption("Genres: " + " | ".join(genres))
            st.write("Price: " + game_details[name]["price"])



st.divider()

st.subheader("About GamerNextDoor")

st.write("GamerNextDoor helps players discover games based on their interests.")

st.write("It compares game genres and recommends games with similar tags.")

st.write("Our collection currently contains 24 games. More games coming soon!")

#website link - https://codsofttaskno-fz6atskbz8p9tdnxoxsfapp.streamlit.app/
