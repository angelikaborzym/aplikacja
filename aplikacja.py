
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np


# ==========================================
# KONFIGURACJA STRONY
# ==========================================

st.set_page_config(
    page_title="Świąteczny Mikołaj",
    page_icon="🎅",
    layout="centered"
)

st.title("🎅 Stwórz swojego Świętego Mikołaja!")
st.write(
    "Dostosuj wygląd Mikołaja, wybierz kolor skóry "
    "i zdecyduj, ile prezentów ma ze sobą zabrać."
)


# ==========================================
# USTAWIENIA UŻYTKOWNIKA
# ==========================================

st.sidebar.header("🎨 Personalizacja Mikołaja")

kolor_skory = st.sidebar.color_picker(
    "Wybierz kolor skóry:",
    "#FFE0BD"
)

liczba_prezentow = st.sidebar.slider(
    "Liczba prezentów:",
    min_value=1,
    max_value=12,
    value=5,
    step=1
)


# ==========================================
# FUNKCJA RYSUJĄCA MIKOŁAJA
# ==========================================

def rysuj_mikolaja(kolor_skory, liczba_prezentow):

    fig, ax = plt.subplots(figsize=(8, 8))

    fig.patch.set_facecolor('#001933')

    ax.set_aspect('equal')
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.axis('off')

    # --- Tło ---
    ax.add_patch(
        plt.Rectangle(
            (-5, -5), 10, 10,
            color='#001933',
            zorder=0
        )
    )

    # --- Śnieg w tle ---
    rng = np.random.default_rng(42)

    snow_x = rng.uniform(-5, 5, 120)
    snow_y = rng.uniform(-5, 5, 120)
    snow_sizes = rng.uniform(8, 40, 120)

    ax.scatter(
        snow_x, snow_y,
        s=snow_sizes,
        c='white',
        alpha=0.7,
        zorder=1
    )

    # --- Głowa ---
    head = plt.Circle(
        (0, 2), 1,
        color=kolor_skory,
        zorder=3
    )
    ax.add_patch(head)

    # --- Broda ---
    beard = plt.Circle(
        (0, 1.2), 1.2,
        color='white',
        zorder=4
    )
    ax.add_patch(beard)

    # --- Czapka ---
    hat_x = [-1, 0, 1]
    hat_y = [2.5, 4, 2.5]

    ax.fill(
        hat_x, hat_y,
        color='red',
        zorder=5
    )

    pompon = plt.Circle(
        (0, 4), 0.2,
        color='white',
        zorder=6
    )
    ax.add_patch(pompon)

    hat_band = plt.Rectangle(
        (-1, 2.3), 2, 0.2,
        color='white',
        zorder=6
    )
    ax.add_patch(hat_band)

    # --- Ciało ---
    body = plt.Rectangle(
        (-1.5, -1), 3, 3,
        color='red',
        zorder=3
    )
    ax.add_patch(body)

    # --- Pas ---
    belt = plt.Rectangle(
        (-1.5, 0), 3, 0.3,
        color='black',
        zorder=4
    )
    ax.add_patch(belt)

    buckle = plt.Rectangle(
        (-0.3, 0), 0.6, 0.3,
        color='yellow',
        zorder=5
    )
    ax.add_patch(buckle)

    # --- Ręce ---
    left_arm = plt.Rectangle(
        (-3, 0.5), 1.5, 0.3,
        color='red',
        zorder=3
    )
    ax.add_patch(left_arm)

    right_arm = plt.Rectangle(
        (1.5, 0.5), 1.5, 0.3,
        color='red',
        zorder=3
    )
    ax.add_patch(right_arm)

    # --- Worek prezentów ---
    sack = plt.Circle(
        (3.5, -0.5), 1.5,
        color='saddlebrown',
        zorder=2
    )
    ax.add_patch(sack)

    # --- PREZENTY ---
    # Pozycje prezentów
    pozycje = [
        (2.4, -2.5),
        (3.5, -2.5),
        (2.4, -1.5),
        (3.5, -1.5),
        (2.4, -0.5),
        (3.5, -0.5),
        (2.4, 0.5),
        (3.5, 0.5),
        (2.4, 1.5),
        (3.5, 1.5),
        (2.4, 2.5),
        (3.5, 2.5)
    ]

    kolory_prezentow = [
        'gold',
        'limegreen',
        'royalblue',
        'deeppink',
        'orange',
        'purple',
        'cyan',
        'red',
        'yellow',
        'turquoise',
        'pink',
        'lightgreen'
    ]

    for i in range(liczba_prezentow):

        x, y = pozycje[i]
        kolor = kolory_prezentow[i]

        # Pudełko
        prezent = plt.Rectangle(
            (x - 0.35, y - 0.3),
            0.7, 0.6,
            color=kolor,
            zorder=7
        )
        ax.add_patch(prezent)

        # Pionowa wstążka
        ax.add_patch(
            plt.Rectangle(
                (x - 0.07, y - 0.3),
                0.14, 0.6,
                color='white',
                zorder=8
            )
        )

        # Pozioma wstążka
        ax.add_patch(
            plt.Rectangle(
                (x - 0.35, y - 0.05),
                0.7, 0.1,
                color='white',
                zorder=8
            )
        )

    # --- Nogi ---
    left_leg = plt.Rectangle(
        (-1, -3), 0.8, 2,
        color='red',
        zorder=3
    )
    ax.add_patch(left_leg)

    right_leg = plt.Rectangle(
        (0.2, -3), 0.8, 2,
        color='red',
        zorder=3
    )
    ax.add_patch(right_leg)

    # --- Buty ---
    left_shoe = plt.Rectangle(
        (-1, -3.5), 1, 0.5,
        color='black',
        zorder=4
    )
    ax.add_patch(left_shoe)

    right_shoe = plt.Rectangle(
        (0.2, -3.5), 1, 0.5,
        color='black',
        zorder=4
    )
    ax.add_patch(right_shoe)

    # --- Twarz ---
    ax.add_patch(
        plt.Circle(
            (-0.3, 2.2), 0.1,
            color='black',
            zorder=6
        )
    )

    ax.add_patch(
        plt.Circle(
            (0.3, 2.2), 0.1,
            color='black',
            zorder=6
        )
    )

    ax.add_patch(
        plt.Circle(
            (0, 1.9), 0.1,
            color='#ff9999',
            zorder=6
        )
    )

    # --- Dodatkowy śnieg ---
    for i in range(50):

        x = rng.uniform(-5, 5)
        y = rng.uniform(-5, -2)
        size = rng.uniform(5, 20)

        if abs(x) < 2:
            size *= 1.5

        ax.scatter(
            x, y,
            s=size,
            c='white',
            alpha=0.8,
            zorder=9
        )

    plt.tight_layout()

    return fig


# ==========================================
# WYŚWIETLENIE MIKOŁAJA W STREAMLIT
# ==========================================

fig = rysuj_mikolaja(
    kolor_skory,
    liczba_prezentow
)

st.pyplot(fig, use_container_width=True)

plt.close(fig)


# ==========================================
# PODSUMOWANIE
# ==========================================

st.success("🎄 Twój Mikołaj jest gotowy!")

st.write(f"🎁 Liczba prezentów: **{liczba_prezentow}**")
st.write(f"🎨 Wybrany kolor skóry: **{kolor_skory}**")

st.caption("Wesołych Świąt! 🎅")
