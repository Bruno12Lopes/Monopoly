
def init_properties_list():
    # name, price, status, caução_paga_por_cair_na_casa
    return [["Inicio", 0, "Start", 200, "Todos",False]
        , ["casa de canetas", 150, "Sold", 30, "",False]
        , ["casa do choro", 120, "Free", 20, "",False]
        , ["casa de natal", 150, "Free", 25, "",False]
        , ["casa de fim de ano", 300, "Free", 30, "",False]
        , ["casa de férias", 400, "Free", 40, "",False]
        , ["casa de bombeiros", 1200, "Free", 120, "",False]
        , ["casa de cortinados", 50, "Free", 10, "",False]
        , ["casa de computadores", 1100, "Free", 110, "",False]
        , ["casa de cafés", 2200, "Free", 220, "",False]
        , ["casa do sofrimento", 700, "Free", 70, "",False]
        , ["casa de coitados", 800, "Free", 80,"",False]
        , ["casa de adormecidos", 900, "Free", 90, "",False]
        , ["casa de pobres", 2000, "Free", 20, "",False]
        , ["casa de ricos", 400, "Free", 40, "",False]
        , ["casa de jogadores", 300, "Free", 30, "",False]
        , ["casa de sonhadores", 100, "Free", 10, "",False]
        , ["casa de pensadores", 50, "Free", 5, "",False]
        , ["casa de leitores", 50, "Free", 5, "",False]
        , ["casa de compressão", 10, "Free", 5, "",False]
        , ["casa de taxistas", 20, "Free", 2, "",False]
        , ["casa do choro", 40, "Free", 4, "",False]
        , ["casa de lamentação", 600, "Free", 60, "",False]
        , ["casa de móveis", 500, "Free", 50, "",False]
        , ["casa de sofás", 900, "Free", 90, "",False]
        , ["casa de colunas", 500, "Free", 50, "",False]]

#colocar nas utilities e importar
def get_player(players_list, playerIndex):
    return players_list[playerIndex]
def get_property(properties_list, propertyIndex):
    return properties_list[propertyIndex]

