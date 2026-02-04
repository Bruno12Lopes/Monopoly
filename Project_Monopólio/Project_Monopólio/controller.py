# Tópicos do jogo a jogar
import sys
import random
from PropertyPossibleStatusEnum import *
from Utilities import *

property_name_index = 0
property_price_index = 1
property_type_index = 2
property_payment_index = 3
property_onwer_index = 4
property_with_house = 5
player_name_index = 0
player_balance_index = 2
player_age_index = 1
player_payment_index = 3


def WhatisIndex(lista_jogadores, nome_jogador):
    for i in range(len(lista_jogadores)):
        for f in range(len(lista_jogadores)):
            if (lista_jogadores[i][f] == nome_jogador):
                return i


def Menu2(entrada_jogo):
    match entrada_jogo:
        case str('1'):
            return 1
        case int(2):
            return True
        case int(3):
            return True
        case int(4):
            return True
        case int(5):
            return True
        case int(6):
            return True
        case int(7):
            return True
        case int(8):
            return True
        case int(9):
            return True


def Menu(entrada):
    match entrada:
        case str('RP'):
            return False
        case str('EXIT'):
            sys.exit()
        case str('START'):
            return True
        case str('SP'):
            return 2
        case _:
            return 3



def VerificaJogador(lista,nome):
    for jog in lista:
        if(jog[0] == nome):
            return True  
        if(jog[0] != nome):  
            return False
        
def RegistrarJogador(nome,idade,lista):
    if(VerificaJogador(lista,nome) == True):
        return False
    else:
        #nome, idade, dinheiro , posição
        standard = [nome,idade,2000, 0, False]
        lista.append(standard)
        return lista


# returns 1 if sucess, 2 if the house i not free and money was decucted form the player whom wanted to buy, 0 if mortgaged
def buy_house(players_list, playerIndex, properties_list, propertyIndex):
    player = players_list[playerIndex]  # [nome,idade,2000,0] player
    property = properties_list[propertyIndex]  # ["casa do choro", 120, "Free", 20, ""] property

    player_total_balance = player[2]
    property_price = property[1]
    property_status = property[2]
    # se propriedade não esta a venda

    if(property[4] == player[0]):
        return 3

    if (property_status == PropertyPossibleStatusEnum.MORTGAGE.value):
        return 0
    if (player_total_balance >= property[1]):

        # reduce the paid price from player total balance
        # change the property status
        player[2] = player[2] - property_price
        property[4] = player[0]  # players name

        ## add the player and the property to its ppsition on the list
        players_list[playerIndex] = player
        property[2] = PropertyPossibleStatusEnum.SOLD.value
        properties_list[propertyIndex] = property

        # property[2] = PropertyPossibleStatusEnum.SOLD.value
        return 1
    return 2


def build_house(players_list, playerIndex, properties_list, propertyIndex):
    builder = get_player(players_list, playerIndex)
    property = get_property(properties_list, propertyIndex)
    print(builder, property)
    building_bagete = 500
    add_pay_for_house = 100
    if (property[property_with_house] == False
            and property[property_onwer_index] == builder[player_name_index]
            and builder[player_balance_index] >= building_bagete):
        property[property_price_index] += building_bagete
        property[property_with_house] = True
        property[player_payment_index] += add_pay_for_house
        builder[player_balance_index] -= building_bagete
        players_list[playerIndex] = builder
        properties_list[propertyIndex] = property
        return 1

    return 0


def pay_rent(players_list, playerIndex, properties_list, propertyIndex):
    buyer = players_list[playerIndex]  # [nome,idade,2000,0] player
    buyer_total_balance = buyer[2]

    property = properties_list[propertyIndex]  # ["casa do choro", 120, "Free", 20, ""] property
    property_status = property[property_type_index]
    property_owner_name = property[property_onwer_index]

    if (buyer[player_name_index] == property_owner_name):
        return 0

    if (
            property_status == PropertyPossibleStatusEnum.FREE.value or property_status == PropertyPossibleStatusEnum.MORTGAGE.value):
        return 3

    if (property_status != PropertyPossibleStatusEnum.FREE.value
            and property_status != PropertyPossibleStatusEnum.MORTGAGE.value and buyer_total_balance >= property[1]):

        for player in players_list:
            if (player[0] == property_owner_name):
                players_list[playerIndex][2] -= property[property_payment_index]
                ownerProperty = WhatisIndex(players_list, property_owner_name)
                players_list[ownerProperty][2] += property[property_payment_index]
                return 1
    else:
        return 2


def HipotecarPropriedade(players_list, playerIndex, properties_list, propertyindex):
    player = players_list[playerIndex]  # [nome,idade,2000,0] player
    # ["casa do choro", 120, "Free", 20, ""] property

    for propertyofPlayer in properties_list:
        if (propertyofPlayer[2] == "Sold" and player[0] == propertyofPlayer[4]):
            properties_list[propertyindex][2] = PropertyPossibleStatusEnum.MORTGAGE.value

            player[2] += propertyofPlayer[1]
            return 1


def DesipotecarPropriedade(players_list, playerIndex, properties_list, propertyindex):
    player = players_list[playerIndex]  # [nome,idade,2000,0] player
    # ["casa do choro", 120, "Free", 20, ""] property

    for propertyofPlayer in properties_list:
        if (propertyofPlayer[2] == "Sold" and player[0] == propertyofPlayer[4]):
            properties_list[propertyindex][2] = PropertyPossibleStatusEnum.SOLD.value
            player[2] -= propertyofPlayer[1]
            return 1


# Codigo por testar 11/1/2024
def sell_house(players_list, playerIndex, properties_list, propertyindex):
    player = players_list[playerIndex]  # [nome,idade,2000,0] player

    for propertyofPlayer in properties_list:
        if (player[0] == propertyofPlayer[4] and properties_list[propertyindex][4] == player[0]):
            player[2] += propertyofPlayer[1]
            properties_list[propertyindex][2] = PropertyPossibleStatusEnum.FREE.value
            properties_list[propertyindex][4] = ""
            return 1



