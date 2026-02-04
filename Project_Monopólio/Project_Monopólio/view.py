import os
import sys

from controller import *
from Utilities import *
from PropertyPossibleStatusEnum import *

#variaveis globais
players = [["Rui", 16, 1500, 0, True], ["Bruno", 32, 1500, 1, True]]  # [nome,idade,2000,0, True] player

properties_list = init_properties_list()

def game_menu():
    print("""
            ******* Start-UP Monopolio's La Familia Edition*******
            -> Buy This Property --------- Press 1
            -> Build On This Property ---- Press 2
            -> Mortage A Property -------- Press 3
            -> Unmortgage A Property ----- Press 4
            -> Sell A House -------------- Press 5
            -> Pass ---------------------- Press 6
            -> EXIT ---------------------- Exit Game
            """)

def menu_without_buy_option():
    print("""
            ******* Start-UP Monopolio's La Familia Edition*******           
            -> Build On This Property ---- Press 2
            -> Mortage A Property -------- Press 3
            -> Unmortgage A Property ----- Press 4
            -> Sell A House -------------- Press 5
            -> Pass ---------------------- Press 6
            -> EXIT ---------------------- Exit Game
            """)

def game_initial_menu():
    print("""
            ******* Start-UP Monopolio's La Familia Edition*******           
            -> Buy This Property --------- Press 1
            -> Pass ---------------------- Press 6
            -> EXIT ---------------------- Exit Game
            """)

def verify_winner(players, properties):
    players_with_money_and_properties = [player for player in players if player[2] > 0]
    players_without_money = [player for player in players if player[2] == 0]

    for player in players_without_money:
        for propriedade in properties: # ["casa de canetas", 150, "Sold", 30, "Bruno","",False]
            if(player[0] == propriedade[4]):
                players_with_money_and_properties.append(player)

    if len(players_with_money_and_properties) == 1:
        winner_name = players_with_money_and_properties[0][0]
        print(f"CONGRATULATIONS: {winner_name} is the winner!")
        return True
    else:
        return False


def view_current_property(property):
    print(f"""The property in which you are: 
                     Name: {property[0]}
                    Price: {property[1]}
                   Status: {property[2]}
                      Fee: {property[3]}
                    Owner: {property[4]}
                Has House: {property[5]}
                    """)

def view_current_player(player): #[nome,idade,2000,0, True] player
    print(f"""The property in which you are: 
                     Name: {player[0]}
                      Age: {player[1]}
           Totoal Balance: {player[2]}
                    Index: {player[3]}
                     Lost: {player[4]}
                    """)


def play():

    winner = False

    while(not winner):
        num_properties = len(properties_list)-1

        player_count = 1 #Permite perceber quem é o proximo a jogar

        while (player_count <= len(players)):
            player_playing = players[player_count - 1]  # [nome,idade,2000,0, False] player


            can_play = False
            for house in properties_list:
                can_play = house[4] == player_playing[0] or player_playing[2] >= 0


            # verificar se o jogador tem dinheiro
            if (not can_play):
                player_playing[4] = False
                player_count += 1

            else:
                print(f"Its you turn  {player_playing[0]}, lets play?")
                print("""
                           ******* Start-UP Monopolio's La Familia Edition*******
                           -> Roll The Dices ------------ Press 1
                           -> EXIT ---------------------- Exit Game
                           """)

                entry = input("Choose one of the options above\n\n")

                num_players = (len(players)) - 1  # NUMERO DE JOGADORES EM INDEX [0, 1, 2, 3]
                if (Menu2(entry) == 1):
                    current_player_position = player_playing[3]

                    acrescimo = random.randint(1, 9)
                    current_player_position += acrescimo

                    if(current_player_position > num_properties):
                        current_player_position -= num_properties

                    print(f"\nYou rolled the dices and got: {acrescimo}\n")
                    print(f"\nMoving to position nº: {current_player_position}\n")

                    player_playing[3] = current_player_position
                    player_playing_index = players.index(player_playing)
                    property = properties_list[current_player_position] # ["casa de canetas", 150, "Sold", 30, "Bruno","",False]



                    if(property[4] != ""
                            and property[4] != player_playing[0]):
                        pay_rent(players, player_playing_index, properties_list, current_player_position)
                        print(f"This property has an owner, so you payed: {property[3]} for your short stay !!!\n")
                        player_count += 1
                    else:
                        view_current_property(property)
                        view_current_player(player_playing)

                        if(property[4] == ""):
                            game_initial_menu()
                        else:
                            menu_without_buy_option()

                        choice = input("Choose one of the options above\n\n")
                        match choice.upper():
                            case "1":
                                match buy_house(players, player_playing_index, properties_list, current_player_position):
                                    case 0:
                                        print("This property is MORTGAGED")
                                    case 1:
                                        print(f"The property is yours now {player_playing[0]}!!!\n")
                                        view_current_property(property)
                                        view_current_player(player_playing)
                                    case 2:
                                        print(f"Sorry, Your balance is below the property price!!!")
                                    case 3:
                                        print(f""" This property is already yours,
                                                take attention to the options(wait next tern)!!!""")
                                player_count += 1
                            case "2":
                                match build_house(players, player_playing_index, properties_list, current_player_position):
                                    case 0:
                                        print(f"""Problem when trying to build the house:
                                                    your current situation: {player_playing}
                                                    property:{property}, """)
                                    case 1:
                                        print(f"""Properties never devalue:
                                                   your current situation: {player_playing}
                                                   property:{property}, """)
                                view_current_property(property)
                                view_current_player(player_playing)
                                player_count += 1
                            case "3":  # Hipotecar Propriedade
                                match HipotecarPropriedade(players, player_playing_index, properties_list, current_player_position):
                                    case 0:
                                        print(f"""Problem when trying to mortgage your property:
                                                    your current situation: {player_playing}
                                                    property:{property}, """)
                                    case 1:
                                        print(f"""Thanks for trusting in our services:
                                                   your current situation: {player_playing}
                                                   property:{property}, """)
                                view_current_property(property)
                                view_current_player(player_playing)
                                player_count += 1
                            case "4":  # Hipotecar Propriedade
                                match DesipotecarPropriedade(players, player_playing_index, properties_list,
                                                             current_player_position):
                                    case 0:
                                        print(f"""Problem when trying to pay your property mortgage:
                                                            your current situation: {player_playing}
                                                            property:{property}, """)
                                    case 1:
                                        print(f"""Thanks for trusting in our services, your mortgage is fully paid:
                                                           your current situation: {player_playing}
                                                           property:{property}, """)
                                view_current_property(property)
                                view_current_player(player_playing)
                                player_count += 1
                            case "5":  # Hipotecar Propriedade
                                match sell_house(players, player_playing_index, properties_list,
                                                current_player_position):
                                    case 0:
                                        print(f"""Problem when trying buy this property:
                                                            your current situation: {player_playing}
                                                            property:{property}, """)
                                    case 1:
                                        print(f"""Thanks for trusting in our services, another property added to your portfolio:
                                                           your current situation: {player_playing}
                                                           property:{property}, """)
                                view_current_property(property)
                                view_current_player(player_playing)
                                player_count += 1
                            case "6":  # Pass
                                player_count += 1
                                pass
                            case "EXIT":  # Sair do jogo
                                sys.exit()
        winner = verify_winner(players, properties_list)




def main():

    verifica = 0
    while(verifica == 0):
        print("""
        ******* Start-UP Monopolio's Buniness*******
        -> START - Start Game
        -> RESTART - Start Game
        -> RP - Registry Player
        -> SP - Show Players
        -> EXIT - Exit Game
        """)

        entry = str(input("choose ur option "))

        if(Menu(entry.upper()) == 2):
            for jogadores in players:
                print(f"Player : {jogadores[0]}")

        if(Menu(entry.upper()) == False):

            comando = input("Insert Name and age with a space between them.\n").split()
            valor = RegistrarJogador(comando[0],comando[1],players)
            if(valor != False):
                print("This User was succefully created")


            elif(valor == False):
                print("This name already exists, please registry with a diferent name.")

            input("please tap Enter to Continue")

        if(Menu(entry.upper()) == 3):
            print("Please choose the options u have Bellow.\n")


    # a , entre True e lista_jogadores estava mal. Foi substituida por "and"
    # Porque lista_jogadores.count() < 2?
        if(Menu(entry.upper()) == True):
            play()




