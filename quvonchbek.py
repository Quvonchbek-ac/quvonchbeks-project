# from unittest import case
#
# c = input("klm;lrg[p;kmkknm'lklm/km/l").lower()
# k1 = int(input("birimchi buyruq (0-onga 1-chapga 2-180): "))
# k2 = int(input("ikkinchi buyruq (0-onga 1-chapga 2-180): "))
#
#
#
#
# chapga = {"s": "g","g":"j","j":"q","q":"s"}
# onga = {"s":"q","q":"j","j":"g","g":"s"}
# teskari = {"s": "j","j": "s","q":"g","g":"q"}
#
#
#
#
#
#
#
#
#
#
#
# match k1:
#     case 0:
#         c = onga[c]
#
#     case 1:
#         c = chapga[c]
#     case 2:
#         c = teskari[c]
#     case _:
#         pass
#
#
# match k2:
#     case 0:
#         c = onga[c]
#     case 1:
#         c = chapga[c]
#     case 2:
#         c = teskari[c]
#     case _:
#         pass
# #
# print("sezar shifrlash dasturi")
# kichik = list("abcdefghijklmnopqrtsuvxyz")
# katta = list("ABCDEFGHIJKLMNOPQRSTUVXYZ")
# print("\nNima qilmoqchisiz")
# print(" 1 - Shifrlash (matnni yashirish)")
# print("deshifrlash (matnni ochish )")
# tanlov = input("\nTanlovingiz (1 yoki 2)")
# matn = input("\nMatnyningiz ")
# kalit = int(input("kalitni kiriting (0-25)"))
# match tanlov:
#
#
#     case "1":
#         kichik_shifr = {kichik[i] : {kichik[(i + kalit) % 26] for i in range(26)}}
#         katta_shifr = { katta[i] : {katta[(i + kalit) % 26] for i in range(26)} }
#     case  "2" :
#         kichik_shifr = {kichik[i] : {kichik[(i - kalit) % 26] for i in range(26)}}
#         katta_shifr = {katta[i] : {katta[(i - kalit) % 26] for i in range(26)} }
#     case _:
#         print("Tanlovingiz error")
#         kichik_shifr = {}
#         katta_shifr = {}
#
#
#
#
# natija_list = [
#     kichik_shifr[harf] if harf in kichik_shifr else
#     katta_shifr[harf] if harf in katta_shifr else
#     harf for harf in matn
#     ]
#
# natija = "".join(natija_list)
#
# match tanlov:
#     case "1":
#         print("\n Shirflangan matn :", natija)
#     case "2":
#         print("\n Shirflangan matn :", nat world",time ,5)
#
#
#
#
# while True:
#     son = input("xumkallamisan")
#     print(son)








# olma = 0
# while olma < 10:
#     print(olma)
#     olma += 1
#
#
# i = 1
# while i < 6:
#     print(i)
#     i += 1
#
#
# i = 5
# while i < 0:
#     print(i)
#     i -= 1
# print("start")
#
#


#
# i = 1
# while i <= 10:
#     print(i)
#     if i == 5:
#         break
#     i += 1
#
#
#
#

#
# i = 0
# while i < 10:
#     i += 1
#     if i == 5:
#         continue
#     print(i)

#




#
#
#
#
#
# i = 1
# while i < 6:
#     print(i)
#     i + 1
# else:
#     print(f"{i}endi 6 dan kichik emas")

#
#
#
#
#
#
# i = 1
# while i <= 10:
#     if i % 2 == 0:
#         print(i)
#     i += 1
#
#
#
#
# i = 1
# yigindi = 0
# while i <= 5:
#     yigindi += i
#     i += 1
# print("yigndi", yigindi)
#
#
#
#
#
# javob = ""
# while javob != "ha":
#      javob = input("Davom etasizmi (ha/yoq): ")
# print("YAxshi davom etamiz")
#
#
# #
# i = 1
# while i < 6:
#     if i == 3:
#         print("3 topilddi toxtatildi")
#         break
#     i += 1
# else:
#     print("3 topilmadi")
#




#
#
# i = 1
# while i <= 3:
#     j = 1
#     while j <= 3:
#         print(f"{i} x {j} = {i * j}")
#         j += 1
#     i += 1









#
# i = 12
# while True:
#     print(i)
#     i = i - 1
#
#
#




# #
# #
# import platform
# import pygame
# import random
#
#
#
# pygame.init()
#
#
#
# W, H = 600, 500
# screen = pygame.display.set_mode((W, H))
# pygame.display.set_caption("xumkalla")
# clock = pygame.time.Clock()
# FON = (20,20,40)
# PLATF = (80, 180,255)
# TOP = (255,100,100)
# MAIN = (255,255,255)
#
#
#
# tezlik = 4
# ball =  0
# font = pygame.font.SysFont("Arial", 28)
#
#
#
# if platforma.colliderect(top):
#     ball += 1
#     tezlik += 0.4
#     top.x = random.randit(20,560)
#     top.y = 0
# if top.y > H:
#     running = False
# keys = pygame.key.get_pressed()
# if keys[pygame.K_LEFT] and platforma.left > 0:
#   if keys[pygame.K_RIGHT] and platforma.right < W:
#
#     top.y += tezlik
#
#
#
# if platforma.colliderect(top):
#     ball += 1
#     tezlik += 0.4
#     top.x = random.randit(20,560)
#     top.y = 0
# if top.y > H:
#     running = False
#
# screen.fill(FON)
# pygame.draw.rect(screen, PLATF, platforma, border_rodius=6)
# pygame.draw.ellipse(screen, TOP, top)
# screen.blit(font.render(f"Ball: {ball}", True, MATN),(10,10))
# pygame.display.flip()
# clock.tick(60)
# screen.fill(FON)
# screen.blit(font.render(f"oyin tugadi! Ball: {ball}", True, TOP),(170,230))
# pygame.display.flip()
# pygame.time.wait(3000)
# pygame.quit()
#
#
#
# import pygame
# import random
#
# pygame.init()
#
# # --- Sozlamalar ---
# W, H = 600, 500
# screen = pygame.display.set_mode((W, H))
# pygame.display.set_caption("To'pni ushla!")
# clock = pygame.time.Clock()
#
# # --- Ranglar ---
# FON   = (20, 20, 40)
# PLATF = (80, 180, 255)
# TOP   = (255, 100, 100)
# MATN  = (255, 255, 255)
#
# # --- Obyektlar ---
# platforma = pygame.Rect(250, 460, 100, 12)  # x, y, kenglik, balandlik
# top = pygame.Rect(random.randint(20, 560), 0, 22, 22)
#
# tezlik = 4      # to'p tushish tezligi
# ball   = 0      # hisobot
#
# font = pygame.font.SysFont("Arial", 28)
#
# # --- Asosiy loop ---
# running = True
# while running:
#
#     # 1. HODISALAR
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
#
#     # 2. HARAKAT
#     keys = pygame.key.get_pressed()
#     if keys[pygame.K_LEFT]  and platforma.left > 0:
#         platforma.x -= 6
#     if keys[pygame.K_RIGHT] and platforma.right < W:
#         platforma.x += 6
#
#     top.y += tezlik  # to'p pastga tushadi
#
#     # 3. TO'QNASHUV
#     if platforma.colliderect(top):        # platforma to'pni ushladimi?
#         ball += 1
#         tezlik += 0.4                     # har safar tezroq
#         top.x = random.randint(20, 560)
#         top.y = 0
#
#     if top.y > H:                         # to'p pastdan chiqib ketdimi?
#         running = False                   # o'yin tugaydi
#
#     # 4. CHIZISH
#     screen.fill(FON)
#     pygame.draw.rect(screen, PLATF, platforma, border_radius=6)
#     pygame.draw.ellipse(screen, TOP, top)
#     screen.blit(font.render(f"Ball: {ball}", True, MATN), (10, 10))
#     pygame.display.flip()
#     clock.tick(60)
#
# # --- O'yin tugadi ---
# screen.fill(FON)
# screen.blit(font.render(f"O'yin tugadi! Ball: {ball}", True, TOP), (170, 230))
# # pygame.display.flip()
# # pygame.time.wait(3000)
# # pygame.quit()
# #
#
#
#
#
#
#
#
#
# import math
# import numpy as np
# import pygame
#
# # --- Konfiguratsiya ---
# COLS, ROWS = 148, 62
# CW, CH = 7, 12
# W, H = COLS * CW, ROWS * CH
# FPS = 30
#
# # Videodagi ASCII materiallar va glitch belgilari
# RAMP = " .:-=+*#%@08"
# SCRAMBLE = "@#$%&*+=?!~^/|\\"
# ALL_CHARS = list(dict.fromkeys(list(RAMP) + list(SCRAMBLE)))
# CHAR_TO_IDX = {c: i for i, c in enumerate(ALL_CHARS)}
# RAMP_IDX = np.array([CHAR_TO_IDX[c] for c in RAMP], dtype=np.int32)
# SCRAMBLE_IDX = np.array([CHAR_TO_IDX[c] for c in SCRAMBLE], dtype=np.int32)
#
# # Ssenariy vaqt belgilari (soniyalarda)
# T_GULP = 9.6
# T_BLACK = 11.2
# T_JUMP = 11.8
# CYCLE_LEN = 16.5
#
#
# def sm(x: np.ndarray) -> np.ndarray:
#     x = np.clip(x, 0.0, 1.0)
#     return x * x * (3.0 - 2.0 * x)
#
#
# def smf(a: float, b: float, x: float) -> float:
#     u = max(0.0, min(1.0, (x - a) / max(b - a, 1e-6)))
#     return u * u * (3.0 - 2.0 * u)
#
#
# def bump(t: float, tc: float, w: float) -> float:
#     return math.exp(-((t - tc) / w) ** 2)
#
#
# def build_glyph_atlas() -> np.ndarray:
#     font = pygame.font.SysFont("consolas,couriernew,monospace", CH + 1, bold=True)
#     atlas = np.zeros((len(ALL_CHARS), CH, CW), dtype=np.float32)
#     for i, ch in enumerate(ALL_CHARS):
#         surf = pygame.Surface((CW, CH))
#         surf.fill((0, 0, 0))
#         if ch != " ":
#             g = font.render(ch, True, (255, 255, 255))
#             surf.blit(g, (0, -1))
#         arr = pygame.surfarray.array3d(surf)[:, :, 0].T
#         atlas[i] = arr / 255.0
#     return atlas
#
#
# def eyelid_open(t: float) -> float:
#     if T_BLACK <= t < T_JUMP:
#         return 0.0
#     if t >= T_JUMP:
#         return 1.15 * smf(T_JUMP, T_JUMP + 0.18, t)
#     op = 0.78 + 0.20 * smf(3.0, 7.5, t)
#     for bt in (2.8, 5.6, 8.2):
#         dt = t - bt
#         if -0.06 <= dt <= 0.18:
#             b = smf(-0.06, 0.02, dt) * (1.0 - smf(0.02, 0.18, dt))
#             op *= max(0.04, 1.0 - 0.96 * b)
#     return op
#
#
# def glitch_amount(t: float) -> float:
#     g = 0.0
#     for tg, w, amp in ((6.2, 0.08, 0.35), (9.5, 0.12, 0.55), (11.15, 0.20, 0.95)):
#         g += amp * bump(t, tg, w)
#     if t >= T_JUMP:
#         tj = t - T_JUMP
#         g = max(g, 0.9 * math.exp(-tj / 0.25) + 0.14 + 0.08 * math.sin(tj * 29.0))
#     return min(1.0, g)
#
#
# def main() -> None:
#     pygame.init()
#     screen = pygame.display.set_mode((W, H))
#     pygame.display.set_caption("crimson_eye.py — ASCII 3D Eye")
#     clock = pygame.time.Clock()
#     hud_font = pygame.font.SysFont("consolas,monospace", 15, bold=True)
#     atlas = build_glyph_atlas()
#
#     # Normalizatsiya qilingan ekran koordinatalari
#     aspect = (COLS * CW) / (ROWS * CH)
#     xs = np.linspace(-aspect, aspect, COLS, dtype=np.float32)[None, :]
#     ys = np.linspace(-1.0, 1.0, ROWS, dtype=np.float32)[:, None]
#
#     # Sklere va teri uchun oldindan hisoblangan shovqin/tomir teksturalari
#     rng_static = np.random.default_rng(42)
#     rad_base = np.hypot(xs, ys)
#     skin_grain = rng_static.uniform(0.0, 1.0, (ROWS, COLS)).astype(np.float32)
#
#     # Qon tomchilari (x_pozitsiya, boshlanish_vaqti, tezlik, qalinlik)
#     tears = [
#         (-0.42, 6.4, 0.28, 0.024),
#         (-0.18, 7.1, 0.24, 0.020),
#         (0.12, 6.8, 0.31, 0.026),
#         (0.36, 7.6, 0.22, 0.019),
#         (-0.55, 8.2, 0.20, 0.018),
#         (0.48, 8.4, 0.25, 0.022),
#     ]
#
#     t = 0.0
#     force_mode: int | None = None  # None = avtomatik, 0 = oddiy, 1 = spiral, 2 = WATCHING
#     click_pulse = 0.0
#
#     running = True
#     while running:
#         dt = clock.tick(FPS) / 1000.0
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 running = False
#             elif event.type == pygame.KEYDOWN:
#                 if event.key == pygame.K_ESCAPE:
#                     running = False
#                 elif event.key == pygame.K_SPACE:
#                     force_mode = 0 if force_mode is None else (force_mode + 1) % 3
#                 elif event.key == pygame.K_a:
#                     force_mode = None
#             elif event.type == pygame.MOUSEBUTTONDOWN:
#                 click_pulse = 1.0
#
#         t = (t + dt) % CYCLE_LEN
#         click_pulse = max(0.0, click_pulse - dt * 1.6)
#
#
#
#
#
#         # Sichqoncha orqali nigoh yo'nalishi
#         mx, my = pygame.mouse.get_pos()
#         gx = ((mx / W) * 2.0 - 1.0) * 0.72
#         gy = ((my / H) * 2.0 - 1.0) * 0.55
#
#         if force_mode == 0:
#             tt = 4.0
#         elif force_mode == 1:
#             tt = 10.4
#         elif force_mode == 2:
#             tt = 13.0 + (t % 3.0)
#         else:
#             tt = t
#
#         jump = tt >= T_JUMP
#         blackout = T_BLACK <= tt < T_JUMP
#         gulp = smf(T_GULP, T_GULP + 1.0, tt) if not jump else 0.0
#         op = eyelid_open(tt)
#         g_amt = glitch_amount(tt)
#
#         # --- 1. Qovoqlar (Asimmetrik bodomsimon shakl) ---
#         ew, eh = 0.96, 0.58 * op
#         xn = np.clip(xs / ew, -1.0, 1.0)
#         arch = np.sqrt(np.maximum(0.0, 1.0 - xn * xn))
#         upper_y = -eh * (arch ** 0.85) + 0.04 * xn
#         lower_y = eh * (arch ** 1.05) + 0.03 * xn
#         in_eye = (ys > upper_y) & (ys < lower_y) & (np.abs(xs) < ew)
#         lid_dist = np.minimum(np.abs(ys - upper_y), np.abs(ys - lower_y))
#
#         # --- 2. 3D Sfera proyeksiyasi va aylanishi ---
#         er = 0.68
#         sx = xs / er
#         sy = ys / er
#         r2 = np.minimum(sx * sx + sy * sy, 1.0)
#         sz = np.sqrt(np.maximum(0.0, 1.0 - r2))
#
#         yaw = float(np.clip(gx + 0.03 * math.sin(tt * 5.0), -0.65, 0.65))
#         pitch = float(np.clip(gy + 0.02 * math.cos(tt * 4.3), -0.45, 0.45))
#         cy, sy_r = math.cos(yaw), math.sin(yaw)
#         cp, sp = math.cos(pitch), math.sin(pitch)
#
#         lx = sx * cy - sz * sy_r
#         tz = sx * sy_r + sz * cy
#         ly = sy * cp - tz * sp
#         lz = sy * sp + tz * cp
#         front = lz > 0.0
#
#         par = 0.06 if not jump else 0.02
#         ix = lx - par * sx
#         iy = ly - par * sy
#         ir = np.hypot(ix, iy)
#         theta = np.arctan2(iy, ix)
#
#         # --- 3. Sklera va qon tomirlari ---
#         light = np.clip(0.32 + 0.68 * (sz * 0.85 - sy * 0.25 - sx * 0.15), 0.0, 1.0)
#         vein_wave = np.sin(theta * 14.0 + ir * 18.0 + np.sin(theta * 5.0) * 2.5)
#         veins = sm((ir - 0.44) / 0.35) * (np.abs(vein_wave) < 0.12).astype(np.float32)
#         vein_intensity = 0.55 + (0.45 if jump else 0.25 * smf(4.0, 9.0, tt))
#
#         sclera_col = np.stack([
#             light * (0.95 - 0.10 * veins) + veins * 0.35 * vein_intensity,
#             light * (0.90 - 0.65 * veins * vein_intensity),
#             light * (0.88 - 0.68 * veins * vein_intensity),
#         ], axis=-1)
#
#         # --- 4. Qizil iris va qorachiq ---
#         iris_r = 0.54 if jump else 0.47
#         in_iris = (ir < iris_r) & front
#         u = np.clip(ir / iris_r, 0.0, 1.0)
#
#         fib = (
#             0.5
#             + 0.28 * np.sin(theta * 28.0 + u * 6.0)
#             + 0.22 * np.cos(theta * 46.0 - u * 10.0)
#         )
#         if gulp > 0.0:
#             spiral = 0.5 + 0.5 * np.sin(u * 26.0 - theta * 3.0 - tt * 12.0)
#             fib = fib * (1.0 - gulp) + spiral * gulp
#
#         limbal = 1.0 - 0.72 * sm((u - 0.76) / 0.24)
#         iris_bright = (0.35 + 0.65 * fib) * limbal * (0.55 + 0.45 * light)
#
#         if jump:
#             slit_w = 0.075 + 0.02 * math.sin(tt * 15.0)
#             slit_h = 0.46
#             pupil_mask = ((ix / slit_w) ** 2 + (iy / slit_h) ** 2) < 1.0
#             iris_col = np.stack([
#                 np.clip(iris_bright * 1.45, 0.0, 1.0),
#                 np.clip(iris_bright * 0.14, 0.0, 1.0),
#                 np.clip(iris_bright * 0.05, 0.0, 1.0),
#             ], axis=-1)
#         else:
#             pupil_r = 0.19 - 0.04 * click_pulse + 0.015 * math.sin(tt * 3.0)
#             pupil_mask = ir < pupil_r
#             iris_col = np.stack([
#                 np.clip(iris_bright * 1.25, 0.0, 1.0),
#                 np.clip(iris_bright * 0.12, 0.0, 1.0),
#                 np.clip(iris_bright * 0.08, 0.0, 1.0),
#             ], axis=-1)
#
#         # Qorachiq va shox parda yaltirashi (specular)
#         iris_col[pupil_mask] = 0.02
#         spec = np.exp(-(((ix + 0.14) ** 2 + (iy + 0.16) ** 2) / 0.0045))
#         iris_col = np.clip(iris_col + spec[..., None] * 0.95, 0.0, 1.0)
#
#
#         eye_col = np.where(in_iris[..., None], iris_col, sclera_col)
#         lid_shadow = sm(lid_dist / 0.08)
#         eye_col *= (0.35 + 0.65 * lid_shadow)[..., None]
#
#         # --- 5. Teri va qon tomchilari ---
#         skin_shade = np.clip(0.28 - 0.14 * rad_base + 0.08 * skin_grain, 0.04, 0.45)
#         skin_col = np.stack([
#             skin_shade * 1.15,
#             skin_shade * 0.72,
#             skin_shade * 0.68,
#         ], axis=-1)
#
#         lid_rim = (lid_dist < 0.018) & (np.abs(xs) < ew)
#         skin_col[lid_rim] = [0.18, 0.04, 0.04]
#
#         frame_col = np.where(in_eye[..., None], eye_col, skin_col)
#
#         if tt > 6.0 and not blackout:
#             for tx, t_start, speed, thick in tears:
#                 if tt > t_start:
#                     drop_y = 0.15 + (tt - t_start) * speed
#                     in_trail = (
#                         (np.abs(xs - tx) < thick * (1.0 - 0.3 * np.clip(ys, 0.0, 1.0)))
#                         & (ys > 0.12)
#                         & (ys < drop_y)
#                         & (~in_eye)
#                     )
#                     frame_col[in_trail] = [0.65, 0.03, 0.03]
#
#         # --- 6. ASCII va Glitch render ---
#         if blackout:
#             screen.fill((0, 0, 0))
#         else:
#             lum = (
#                 0.299 * frame_col[:, :, 0]
#                 + 0.587 * frame_col[:, :, 1]
#                 + 0.114 * frame_col[:, :, 2]
#             )
#             ramp_pos = np.clip((lum * (len(RAMP_IDX) - 1)).astype(np.int32), 0, len(RAMP_IDX) - 1)
#             char_grid = RAMP_IDX[ramp_pos]
#
#             if g_amt > 0.05:
#                 rng = np.random.default_rng(int(tt * 1000))
#                 noise_mask = rng.random((ROWS, COLS)) < (g_amt * 0.35)
#                 rand_chars = rng.choice(SCRAMBLE_IDX, size=(ROWS, COLS))
#                 char_grid = np.where(noise_mask, rand_chars, char_grid)
#
#                 for r in range(ROWS):
#                     if rng.random() < g_amt * 0.25:
#                         shift = int(rng.integers(-8, 9))
#                         char_grid[r] = np.roll(char_grid[r], shift)
#                         frame_col[r] = np.roll(frame_col[r], shift, axis=0)
#
#             # (ROWS, COLS, CH, CW) -> (COLS, CW, ROWS, CH, 3) -> (W, H, 3)
#             glyphs = atlas[char_grid]
#             colored = glyphs[..., None] * frame_col[:, :, None, None, :]
#             img_arr = colored.transpose(1, 3, 0, 2, 4).reshape(W, H, 3)
#             img_uint8 = np.clip(img_arr * 255.0, 0, 255).astype(np.uint8)
#
#             pygame.surfarray.blit_array(screen, img_uint8)
#
#             if jump:
#                 txt = hud_font.render("[ SYSTEM OVERRIDE // WATCHING ]", True, (255, 40, 40))
#                 screen.blit(txt, (16, H - 28))
#
#         pygame.display.flip()
#
#     pygame.quit()
#
#
# if __name__ == "__main__":
#     main()
#
#     import math
#     import random
#     import numpy as np
#     import pygame
#
#     # --- Konfiguratsiya ---
#     COLS, ROWS = 100, 44
#     CW, CH = 9, 16
#     W, H = COLS * CW, ROWS * CH
#     FPS = 60
#
#     # ASCII belgilar va ranglar jadvali
#     CHARS = " .:*#@+-=|/\\^v<>O"
#     CHAR_TO_IDX = {c: i for i, c in enumerate(CHARS)}
#
#
#     def build_glyph_atlas():
#         font = pygame.font.SysFont("consolas,couriernew,monospace", CH, bold=True)
#         atlas = np.zeros((len(CHARS), CH, CW), dtype=np.float32)
#         for i, ch in enumerate(CHARS):
#             surf = pygame.Surface((CW, CH))
#             surf.fill((0, 0, 0))
#             if ch != " ":
#                 g = font.render(ch, True, (255, 255, 255))
#                 surf.blit(g, (0, 0))
#             atlas[i] = pygame.surfarray.array3d(surf)[:, :, 0].T / 255.0
#         return atlas
#
#
#     def draw_text(grid, rgb, row, col, text, color):
#         for i, ch in enumerate(text):
#             c = col + i
#             if 0 <= row < ROWS and 0 <= c < COLS and ch in CHAR_TO_IDX:
#                 grid[row, c] = CHAR_TO_IDX[ch]
#                 rgb[row, c] = color
#
#
#     def main():
#         pygame.init()
#         screen = pygame.display.set_mode((W, H))
#         pygame.display.set_caption("ascii_shooter.py — ASCII Kosmik O'yin")
#         clock = pygame.time.Clock()
#         atlas = build_glyph_atlas()
#
#         rng = random.Random(42)
#
#         # Fon yulduzlari: [x, y, tezlik, belgi]
#         stars = [
#             [rng.uniform(0, COLS - 1), rng.uniform(1, ROWS - 2), rng.uniform(4.0, 18.0),
#              rng.choice([".", ".", ":", "*"])]
#             for _ in range(55)
#         ]
#
#         def reset_game():
#             return {
#                 "ship_x": COLS // 2,
#                 "ship_y": ROWS - 4,
#                 "bullets": [],  # [x, y]
#                 "asteroids": [],  # [x, y, tezlik, hajm]
#                 "particles": [],  # [x, y, vx, vy, hayot]
#                 "score": 0,
#                 "lives": 3,
#                 "spawn_t": 0.0,
#                 "shoot_cd": 0.0,
#                 "game_over": False,
#             }
#
#         st = reset_game()
#         t = 0.0
#
#         running = True
#         while running:
#             dt = clock.tick(FPS) / 1000.0
#             t += dt
#
#             for event in pygame.event.get():
#                 if event.type == pygame.QUIT:
#                     running = False
#                 elif event.type == pygame.KEYDOWN:
#                     if event.key == pygame.K_ESCAPE:
#                         running = False
#                     elif event.key == pygame.K_r and st["game_over"]:
#                         st = reset_game()
#                     elif event.key == pygame.K_SPACE and not st["game_over"] and st["shoot_cd"] <= 0:
#                         st["bullets"].append([float(st["ship_x"]), float(st["ship_y"] - 2)])
#                         st["shoot_cd"] = 0.16
#
#             keys = pygame.key.get_pressed()
#             if not st["game_over"]:
#                 st["shoot_cd"] = max(0.0, st["shoot_cd"] - dt)
#                 move_spd = 42.0 * dt
#                 if keys[pygame.K_LEFT] or keys[pygame.K_a]:
#                     st["ship_x"] = max(3.0, st["ship_x"] - move_spd)
#                 if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
#                     st["ship_x"] = min(COLS - 4.0, st["ship_x"] + move_spd)
#                 if keys[pygame.K_SPACE] and st["shoot_cd"] <= 0:
#                     st["bullets"].append([float(st["ship_x"]), float(st["ship_y"] - 2)])
#                     st["shoot_cd"] = 0.16
#
#                 # Asteroid yaratish (ball oshgani sayin tezlashadi)
#                 st["spawn_t"] -= dt
#                 if st["spawn_t"] <= 0:
#                     diff = min(2.5, 1.0 + st["score"] / 250.0)
#                     st["asteroids"].append([
#                         rng.uniform(3, COLS - 4),
#                         1.0,
#                         rng.uniform(10.0, 20.0) * diff,
#                         rng.choice([1, 2]),
#                     ])
#                     st["spawn_t"] = max(0.22, 0.75 / diff)
#
#                 # O'qlar harakati
#                 for b in st["bullets"]:
#                     b[1] -= 52.0 * dt
#                 st["bullets"] = [b for b in st["bullets"] if b[1] > 1]
#
#                 # Asteroidlar harakati va to'qnashuvlar
#                 sx, sy = int(round(st["ship_x"])), st["ship_y"]
#                 new_asteroids = []
#                 for ast in st["asteroids"]:
#                     ast[1] += ast[2] * dt
#                     ax, ay, _, size = ast
#                     hit = False
#
#                     # O'q bilan to'qnashuv
#                     for b in st["bullets"]:
#                         if abs(b[0] - ax) <= size + 0.6 and abs(b[1] - ay) <= 1.2:
#                             hit = True
#                             b[1] = -10
#                             st["score"] += 10 * size
#                             for _ in range(8):
#                                 ang = rng.uniform(0, 6.28)
#                                 spd = rng.uniform(6, 22)
#                                 st["particles"].append([ax, ay, math.cos(ang) * spd, math.sin(ang) * spd * 0.6, 0.45])
#                             break
#
#                     if hit:
#                         continue
#
#                     # Kema bilan to'qnashuv
#                     if abs(ax - sx) <= size + 1.5 and abs(ay - sy) <= 1.5:
#                         st["lives"] -= 1
#                         for _ in range(14):
#                             ang = rng.uniform(0, 6.28)
#                             spd = rng.uniform(8, 26)
#                             st["particles"].append([sx, sy, math.cos(ang) * spd, math.sin(ang) * spd * 0.6, 0.6])
#                         if st["lives"] <= 0:
#                             st["game_over"] = True
#                         continue
#
#                     if ast[1] < ROWS - 2:
#                         new_asteroids.append(ast)
#
#                 st["asteroids"] = new_asteroids
#                 st["bullets"] = [b for b in st["bullets"] if b[1] > 1]
#
#             # Portlash zarrachalari
#             for p in st["particles"]:
#                 p[0] += p[2] * dt
#                 p[1] += p[3] * dt
#                 p[4] -= dt
#             st["particles"] = [p for p in st["particles"] if p[4] > 0]
#
#             # --- ASCII Kadrni chizish ---
#             grid = np.zeros((ROWS, COLS), dtype=np.int32)
#             rgb = np.zeros((ROWS, COLS, 3), dtype=np.float32)
#
#             # 1. Yulduzlar
#             for star in stars:
#                 star[1] += star[2] * dt
#                 if star[1] >= ROWS - 1:
#                     star[1] = 1.0
#                     star[0] = rng.uniform(0, COLS - 1)
#                 r, c = int(star[1]), int(star[0])
#                 grid[r, c] = CHAR_TO_IDX[star[3]]
#                 rgb[r, c] = (0.35, 0.42, 0.65)
#
#             # 2. Portlash zarrachalari
#             for px, py, _, _, life in st["particles"]:
#                 r, c = int(round(py)), int(round(px))
#                 if 1 <= r < ROWS - 1 and 0 <= c < COLS:
#                     grid[r, c] = CHAR_TO_IDX["*" if life > 0.2 else "."]
#                     rgb[r, c] = (1.0, 0.55 * (life / 0.5), 0.15)
#
#             # 3. O'qlar
#             for bx, by in st["bullets"]:
#                 r, c = int(round(by)), int(round(bx))
#                 if 1 <= r < ROWS - 1 and 0 <= c < COLS:
#                     grid[r, c] = CHAR_TO_IDX["|"]
#                     rgb[r, c] = (0.3, 1.0, 0.95)
#
#             # 4. Asteroidlar
#             for ax, ay, _, size in st["asteroids"]:
#                 r, c = int(round(ay)), int(round(ax))
#                 if size == 1:
#                     draw_text(grid, rgb, r, c - 1, "<O>", (0.95, 0.45, 0.30))
#                 else:
#                     draw_text(grid, rgb, r - 1, c - 1, "/#\\", (1.0, 0.35, 0.25))
#                     draw_text(grid, rgb, r, c - 2, "<@@@>", (0.95, 0.25, 0.20))
#                     draw_text(grid, rgb, r + 1, c - 1, "\\#/", (0.85, 0.20, 0.18))
#
#             # 5. Kosmik kema
#             if not st["game_over"]:
#                 sx, sy = int(round(st["ship_x"])), st["ship_y"]
#                 draw_text(grid, rgb, sy - 1, sx, "^", (0.4, 1.0, 0.5))
#                 draw_text(grid, rgb, sy, sx - 2, "/=O=\\", (0.3, 0.9, 1.0))
#                 flame = "v" if int(t * 25) % 2 == 0 else ":"
#                 draw_text(grid, rgb, sy + 1, sx, flame, (1.0, 0.7, 0.2))
#
#             # 6. Yuqori HUD paneli
#             hud_left = f" BALL: {st['score']}   JON: {'*' * st['lives']} "
#             hud_right = " [A/D yoki <-/->: Yurish | SPACE: Otish] "
#             draw_text(grid, rgb, 0, 1, hud_left, (0.95, 0.95, 0.45))
#             draw_text(grid, rgb, 0, COLS - len(hud_right) - 1, hud_right, (0.65, 0.75, 0.85))
#
#
#         if st["game_over"]:
#             msg1 = "=== O'YIN TUGADI ==="
#             msg2 = f"YAKUNIY BALL: {st['score']}  |  Qayta boshlash: [R]"
#             draw_text(grid, rgb, ROWS // 2 - 1, (COLS - len(msg1)) // 2, msg1, (1.0, 0.25, 0.25))
#             draw_text(grid, rgb, ROWS // 2 + 1, (COLS - len(msg2)) // 2, msg2, (1.0, 0.9, 0.4))
#
#         # Vektorlashtirilgan ASCII render
#         masks = atlas[grid]
#         frame = (masks[..., None] * np.clip(rgb, 0.0, 1.0)[:, :, None, None, :] * 255.0).astype(np.uint8)
#         frame = frame.transpose(0, 2, 1, 3, 4).reshape(H, W, 3)
#         pygame.surfarray.blit_array(screen, frame.transpose(1, 0, 2))
#         pygame.display.flip()
#
#     pygame.quit()
#
#
# if __name__ == "__main__":
#     main()
#



















































































































































