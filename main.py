import pygame as pg
window = pg.display.set_mode((700,500))
window.fill((64, 224, 208))
clock = pg.time.Clock()
flag = True
while flag == True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            flag = False
    pg.display.update()
    clock.tick(60)