from typing import List
import pygame
from code.Coin import Coin
from code.PlayerShot import PlayerShot
from code.entity import Entity
from code.player import Player
from code.police import Police
from code.Const import WIN_WIDTH

class EntityMediator:
    @staticmethod
    def __verify_collision_window(ent: Entity):
        if isinstance(ent, Police) and ent.rect.right < 0:
            ent.health = 0
        if isinstance(ent, PlayerShot) and (ent.rect.right <= 0 or ent.rect.left >= WIN_WIDTH):
            ent.health = 0
        if isinstance(ent, Coin) and ent.rect.right < 0:
            ent.health = 0

    @staticmethod
    def __verify_collision_entity(ent1, ent2):
        now = pygame.time.get_ticks()
        valid_collision = False
        if isinstance(ent1, Player) and isinstance(ent2, Police):
            valid_collision = True
        if isinstance(ent1, Police) and isinstance(ent2, PlayerShot):
            valid_collision = True
        # Permite colidir independentemente da ordem de inserção na lista.
        if isinstance(ent2, Police) and isinstance(ent1, PlayerShot):
            valid_collision = True
        if isinstance(ent1, Player) and isinstance(ent2, Coin):
            if ent2.health > 0 and ent1.rect.colliderect(ent2.rect):
                EntityMediator.__collect_coin(ent1, ent2)
                return
        elif isinstance(ent2, Player) and isinstance(ent1, Coin):
            if ent1.health > 0 and ent2.rect.colliderect(ent1.rect):
                EntityMediator.__collect_coin(ent2, ent1)
                return
        if valid_collision and (
            ent1.rect.right >= ent2.rect.left and ent1.rect.left <= ent2.rect.right
            and ent1.rect.bottom >= ent2.rect.top and ent1.rect.top <= ent2.rect.bottom
        ):
            if now - ent1.last_hit_time > 500 and now - ent2.last_hit_time > 500:
                ent1.health -= ent2.damage
                ent2.health -= ent1.damage
                ent1.last_dmg = ent2.name
                ent2.last_dmg = ent1.name
                ent1.last_hit_time = now
                ent2.last_hit_time = now

    @staticmethod
    def __give_score(police: Police, entity_list: list[Entity]):
        if police.last_dmg == 'Player1_ChaserTrap':
            for ent in entity_list:
                if ent.name in ('Player1', 'Player1_Chaser'):
                    ent.score += police.score
        elif police.last_dmg == 'Player2_ChaserTrap':
            for ent in entity_list:
                if ent.name in ('Player2', 'Player2_Chaser'):
                    ent.score += police.score

    @staticmethod
    def __collect_coin(player, coin):
        player.score += coin.score
        coin.health = 0

    @staticmethod
    def verify_collision(entity_list: List[Entity]):
        for i in range(len(entity_list)):
            entity1 = entity_list[i]
            EntityMediator.__verify_collision_window(entity1)
            for j in range(i + 1, len(entity_list)):
                EntityMediator.__verify_collision_entity(entity1, entity_list[j])

    @staticmethod
    def verify_health(entity_list: List[Entity]):
        for ent in entity_list[:]:
            if ent.health <= 0:
                if isinstance(ent, Police):
                    EntityMediator.__give_score(ent, entity_list)
                entity_list.remove(ent)
