import pygame,pyautogui,random
pygame.init()
WIDTH,HEIGHT=pyautogui.size()

warzone=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("war of humanity")

#ship dimensions
sw,sh=WIDTH/16,HEIGHT/9

#images
bg=pygame.transform.scale(pygame.image.load("spacebg.jpg"),(WIDTH,HEIGHT))
sp1=pygame.transform.scale(pygame.image.load("protector.png"),(sw,sh))
sp1=pygame.transform.rotate(sp1,90)
sp2=pygame.transform.rotate(pygame.transform.scale(pygame.image.load("invader.png"),(sw,sh)),-90)
BORDER=pygame.Rect(WIDTH/2-10,0,20,HEIGHT)

#display
def display_window():
    warzone.blit(bg,(0,0))
    warzone.blit(sp1,(100,HEIGHT/2))
    warzone.blit(sp2,(WIDTH-100,HEIGHT/2))
    pygame.draw.rect(warzone,"red",BORDER)
    pygame.display.update()
    #print(sp1)


#main execution
def main():
    red=pygame.Rect(100,HEIGHT/2,sw,sh)
    yellow=pygame.Rect(WIDTH-100,HEIGHT/2,sw,sh)
    gameover=False
    while not gameover:
        for e in pygame.event.get():
            print(e)
            if e.type==pygame.QUIT:
                pygame.quit()



        display_window()
main()

