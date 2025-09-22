from tool import *
from Sprit import *
from Group import *
from Support import *

class GAME:
    def __init__(self):
        pygame.init() 
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
        pygame.display.set_caption('figthers')
        self.clock = pygame.time.Clock()
        self.running = True

        self.all_sp = AllSprites()
        self.Coll_sp = pygame.sprite.Group()
        self.load_assets()
        self.Setup()
    
    def load_assets(self):
        self.player_frames = import_folder('Image','Knight2')
        self.villians_frames = import_folder('Image','bomb')

    def Setup(self):
        map = load_pygame(join("World2","world_main.tmx")) 
        for x , y , image in map.get_layer_by_name("Tile Layer 1").tiles():
            Sprite((x * TILE_SIZE,y * TILE_SIZE),image , (self.all_sp,self.Coll_sp))

        for obj in map.get_layer_by_name('Object'):
            if obj.name == "Player":
                self.player = Player((obj.x,obj.y) ,self.all_sp ,self.Coll_sp ,self.player_frames)

        villians(self.villians_frames, (500,600), self.all_sp) 

    def Start(self):
        while self.running:
            delta = self.clock.tick(FRAMERATE) / 1000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                
            self.all_sp.update(delta)

            self.display_surface.fill(BG_COLOR)
            self.all_sp.draw(self.player.rect.center )
            pygame.display.update()

        pygame.quit()


if __name__ == '__main__':
    game = GAME()
    game.Start()
