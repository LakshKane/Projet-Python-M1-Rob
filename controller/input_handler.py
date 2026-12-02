import pygame


MAPPING = {
    pygame.K_UP:     "accelerate",
    pygame.K_DOWN:     "decelerate",
    pygame.K_LEFT:   "turn_left",
    pygame.K_RIGHT:  "turn_right",
    pygame.K_RETURN: "Use item"
}
MAPPING_P2 = {
    pygame.K_z: "accelerate",
    pygame.K_s : "decelerate",
    pygame.K_q : "turn_left",
    pygame.K_d : "turn_right",
    pygame.K_e:  "Use item"
}

 
class InputHandler:

    def __init__(self):
        self.mapping1 = MAPPING
        self.mapping2 = MAPPING_P2

    def get_inputs_p1(self) -> dict:
        keys = pygame.key.get_pressed()
        p = {action: False for action in self.mapping1.values()}

        for key, action in self.mapping1.items():
            if keys[key]:
                p[action] = True

        return p

    def get_inputs_p2(self) -> dict:
        keys = pygame.key.get_pressed()
        p = {action: False for action in self.mapping2.values()}

        for key, action in self.mapping2.items():
            if keys[key]:
                p[action] = True

        return p
