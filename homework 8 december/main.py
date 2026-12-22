import pygame
import random
pygame.init()

GAME_TIME = 60
WIDTH = 1000
HEIGHT = 500
FRUIT_SPEED = 2
FPS = 60
BASKET_SPEED = 5
DELAY = 200

game_over = False

score = 0

delay_count = 0

counter_font = pygame.font.SysFont('timesnewroman', 50)

win_font = pygame.font.SysFont('timesnewroman', 70)

screen = pygame.display.set_mode((WIDTH, HEIGHT))

class Fruit(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.images = ['assets/apple.png', 'assets/cherry.png', 'assets/mango.png', 'assets/orange.png', 'assets/pineapple.png', 'assets/strawberry.png' ]
        self.image_path = random.choice(self.images)
        self.image = pygame.image.load(self.image_path)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = 0
        
    def update(self):
        # Move fruit downwards
        self.rect.y += FRUIT_SPEED

        # Remove fruit when it leaves the screen
        if self.rect.top > HEIGHT:
            self.kill()

fruits = pygame.sprite.Group()

class Basket(pygame.sprite.Sprite):
    def __init__(self, x, y, image_path, controls):
        super().__init__()
        self.image = pygame.image.load(image_path)
        self.controls = controls
        self.rect = self.image.get_rect(topleft = (x,y))

    def move(self, pressed_keys):
        if pressed_keys[self.controls['left']]:
            self.rect.x -= BASKET_SPEED
        if pressed_keys[self.controls['right']]:
            self.rect.x += BASKET_SPEED

        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WIDTH, self.rect.right)

basket = Basket(400, 400, "assets/basket.png", {
    'left': pygame.K_LEFT,
    'right': pygame.K_RIGHT
})

baskets = pygame.sprite.Group()
baskets.add(basket)

def draw():
    screen.fill("pink")
    fruits.draw(screen)
    baskets.draw(screen)
    score_text = counter_font.render(f"Score: {score}", True, "black")
    screen.blit(score_text, (20, 20))
    pygame.display.update()
    

def collide():
    global score
    for fruit in fruits:
        if fruit.rect.colliderect(basket.rect):
            score = score + 1
            fruit.kill()

def main():
    global delay_count
    while True:
        draw()
        fruits.update()
        collide()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()

        if delay_count > DELAY:
            fruit = Fruit()
            fruits.add(fruit)
            delay_count = 0
        delay_count += 1

        pressed_keys = pygame.key.get_pressed()
        basket.move(pressed_keys)

    pygame.quit()



main()
