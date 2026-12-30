
import art
import random

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

escolha = input("Você deseja jogar uma partida de Blackjack? Digite 's' para sim ou 'n' para não\n")

while escolha == 's':

    print("\n" * 50)
    print(art.logo)

    carta1 = random.choice(cards)
    carta2 = random.choice(cards)
    cartas = [carta1, carta2]

    cartacomputador1 = random.choice(cards)
    cartacomputador2 = random.choice(cards)
    cartascomputador = [cartacomputador1, cartacomputador2]

    while 11 in cartas and sum(cartas) > 21:
        cartas[cartas.index(11)] = 1

    while 11 in cartascomputador and sum(cartascomputador) > 21:
        cartascomputador[cartascomputador.index(11)] = 1

    print(f"Suas cartas são: {cartas}, soma atual: {sum(cartas)}")
    print(f"A primeira carta do computador é: {cartacomputador1}")

    if sum(cartas) == 21 and sum(cartascomputador) == 21:
        print("Os dois tiraram Blackjack! Empate!")

    elif sum(cartas) == 21:
        print("BlackJack! Você vence!")

    elif sum(cartascomputador) == 21:
        print("O computador tirou um Blackjack! Você perde :(")

    else:

        escolha2 = input("Digite 's' para receber uma nova carta, 'n' para passar: ")

        while escolha2 == 's':

            novacarta = random.choice(cards)
            cartas.append(novacarta)

            while 11 in cartas and sum(cartas) > 21:
                cartas[cartas.index(11)] = 1

            if sum(cartas) > 21:
                print(f"Suas cartas são: {cartas}, soma atual: {sum(cartas)}")
                print("A soma das suas cartas é maior que 21.")
                print("Você perde :(")
                break

            elif sum(cartas) == 21:
                print(f"Suas cartas são: {cartas}, soma atual: {sum(cartas)}")
                print("Você chegou a 21!")

            else:
                print(f"Suas cartas são: {cartas}, soma atual: {sum(cartas)}")
                print(f"A primeira carta do computador é: {cartacomputador1}")

            escolha2 = input("Digite 's' para receber uma nova carta, 'n' para passar: ")

        if sum(cartas) <= 21:

            while sum(cartascomputador) < 17:
                cartascomputador.append(random.choice(cards))

                while 11 in cartascomputador and sum(cartascomputador) > 21:
                    cartascomputador[cartascomputador.index(11)] = 1

            print("\n--- RESULTADO FINAL ---")
            print(f"Suas cartas: {cartas} | Pontuação: {sum(cartas)}")
            print(f"Cartas do computador: {cartascomputador} | Pontuação: {sum(cartascomputador)}")

            if sum(cartascomputador) > 21:
                print("O computador ultrapassou 21. Você ganha!")

            elif sum(cartascomputador) == sum(cartas):
                print("Empate!")

            elif sum(cartascomputador) > sum(cartas):
                print("O computador vence! Você perde :(")

            else:
                print("Você vence! Parabéns :3")

    escolha = input("\nVocê deseja jogar uma nova partida de Blackjack? Digite 's' para sim ou 'n' para não: ")

print("Obrigado por jogar!")
