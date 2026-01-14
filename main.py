import pygame
import sys
import os
import random
import time
import math # Kita butuh 'math' untuk animasi denyutan

# --- 1. Inisialisasi Pygame ---
pygame.init()

# --- 2. Pengaturan Layar ---
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("KUCING DAPUR - Estetik Version")

# --- 3. Warna (Disesuaikan dengan estetika) ---
WARNA_HITAM = (0, 0, 0)
WARNA_PUTIH = (255, 255, 255)
WARNA_MERAH_DARAH = (255, 0, 0)
WARNA_HIJAU_CERAH = (0, 255, 0)
WARNA_KUNING_EMAS = (255, 215, 0) # Untuk animasi bintang

# Warna Teks Menu (disesuaikan dengan bg_menu.png)
WARNA_TEKS_JUDUL = (89, 48, 26) # Cokelat tua pekat
WARNA_TEKS_TOMBOL = (120, 60, 30) # Cokelat
WARNA_TEKS_TOMBOL_HOVER = (237, 145, 87) # Oranye muda dari kucing

# Warna Teks Game (disesuaikan dengan bg_dapur.png)
WARNA_TEKS_GAME = (255, 250, 230) # Krem (Putih gading)
WARNA_BAYANGAN_TEKS = (40, 40, 40) # Bayangan hitam transparan

# Warna Panel UI
WARNA_PANEL_UI = (10, 10, 10, 180) # Hitam semi-transparan (180 = alpha)

# --- 4. Game State ---
game_state = "menu" # menu, game, settings, game_over

# --- 5. Font (Menggunakan font custom) ---
FONT_PATH = os.path.join(os.path.dirname(__file__), 'assets', 'font', 'font_lucu.ttf') # GANTI DENGAN NAMA FONT KAMU

try:
    font_judul = pygame.font.Font(FONT_PATH, 80)
    font_tombol = pygame.font.Font(FONT_PATH, 35)
    font_ui_header = pygame.font.Font(FONT_PATH, 30)
    font_ui_resep = pygame.font.Font(FONT_PATH, 28)
    font_game_over = pygame.font.Font(FONT_PATH, 60)
except Exception as e:
    print(f"ERROR: Tidak bisa memuat font custom: {e}. Menggunakan font default.")
    font_judul = pygame.font.SysFont(None, 80)
    font_tombol = pygame.font.SysFont(None, 35)
    font_ui_header = pygame.font.SysFont(None, 30)
    font_ui_resep = pygame.font.SysFont(None, 28)
    font_game_over = pygame.font.SysFont(None, 60)

# --- 6. Path Aset Gambar ---
ASSET_PATH_IMAGE = os.path.join(os.path.dirname(__file__), 'assets', 'image')

def load_image(name, scale=1):
    fullname = os.path.join(ASSET_PATH_IMAGE, name)
    try:
        image = pygame.image.load(fullname)
        if image.get_alpha() is None:
            image = image.convert()
        else:
            image = image.convert_alpha()
        if scale != 1:
            size = image.get_size()
            image = pygame.transform.scale(image, (int(size[0]*scale), int(size[1]*scale)))
        return image
    except pygame.error as message:
        print(f"ERROR: Tidak bisa memuat gambar: {name}")
        print(f"Pastikan file '{name}' ada di folder '{ASSET_PATH_IMAGE}'")
        raise SystemExit(message)

# --- 7. FUNGSI BARU: DRAW TEXT DENGAN BAYANGAN ---
def draw_text_with_shadow(text, font, color, shadow_color, x, y, center=False):
    shadow_surf = font.render(text, True, shadow_color)
    shadow_rect = shadow_surf.get_rect()
    if center:
        shadow_rect.center = (x + 2, y + 2)
    else:
        shadow_rect.topleft = (x + 2, y + 2)
    screen.blit(shadow_surf, shadow_rect)
    
    text_surf = font.render(text, True, color)
    text_rect = text_surf.get_rect()
    if center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)
    screen.blit(text_surf, text_rect)
    return text_rect

# --- 8. Muat Semua Aset Gambar ---
try:
    # Latar Belakang (FIX)
    raw_bg_menu = load_image('bg_menu.png')
    raw_bg_game = load_image('bg_dapur.png')
    bg_menu_img = pygame.transform.scale(raw_bg_menu, (SCREEN_WIDTH, SCREEN_HEIGHT))
    bg_dapur_img = pygame.transform.scale(raw_bg_game, (SCREEN_WIDTH, SCREEN_HEIGHT))

    # ==============================================================
    # === PERBAIKAN LOGIKA BAHAN ===
    # ==============================================================
    # Bahan Makanan (untuk tombol)
    ikan_btn_img = load_image('ikan.png', scale=0.35) 
    susu_btn_img = load_image('susu.png', scale=0.35)
    kucing_btn_img = load_image('kucing_pelanggan.png', scale=0.35) # Kita pakai gambar kucing

    # Bahan Makanan (untuk display di resep & masakan)
    ikan_item_img = load_image('ikan.png', scale=0.2) 
    susu_item_img = load_image('susu.png', scale=0.2)
    kucing_item_img = load_image('kucing_pelanggan.png', scale=0.2) # Versi kecil
    
    # DAGING DIHAPUS. KUCING ADALAH BAHAN KETIGA.
    # ==============================================================
    
except SystemExit:
    pygame.quit()
    sys.exit()

# ==============================================================
# === GANTI 'daging' JADI 'kucing' ===
# ==============================================================
ITEM_IMAGES = {'ikan': ikan_item_img, 'susu': susu_item_img, 'kucing': kucing_item_img}
# ==============================================================

# --- 9. Pengaturan Game & Variabel ---
clock = pygame.time.Clock()
FPS = 60
game_state = "menu"
skor = 0
nyawa = 3
MAX_NYAWA = 3
GAME_DURATION = 90 # Detik
start_time = 0
current_time = 0

# Resep
# ==============================================================
ALL_INGREDIENTS = ['ikan', 'susu', 'kucing'] # DAGING HILANG, KUCING MASUK
# ==============================================================
current_recipe = []
prepared_ingredients = []
RECIPE_LENGTHS = [2, 2, 3] # Panjang resep
recipe_level = 0

# Animasi
global_tick = 0 
star_particles = [] 
button_feedback = {} 
# HAPUS SEMUA LOGIKA 'kucing_pelanggan'

# ==============================================================
# === PERBAIKAN TATA LETAK TOMBOL ===
# ==============================================================
# --- 10. Tata Letak UI (Rectangles) ---
# Panel UI (Semi-transparan)
UI_HEADER_PANEL = pygame.Rect(0, 0, SCREEN_WIDTH, 70)
UI_RESEP_PANEL = pygame.Rect(30, 90, 450, 130) # Kiri Atas
UI_MASAK_PANEL = pygame.Rect(30, 240, 450, 130) # Kiri Tengah

# Posisi Tombol Bahan (FIX NAPAK DI MEJA)
MEJA_Y_POS = SCREEN_HEIGHT - 60 # Y-posisi TENGAH dari tombol bahan
ikan_btn_rect = ikan_btn_img.get_rect(center=(SCREEN_WIDTH // 4, MEJA_Y_POS))
susu_btn_rect = susu_btn_img.get_rect(center=(SCREEN_WIDTH // 2, MEJA_Y_POS))
kucing_btn_rect = kucing_btn_img.get_rect(center=(SCREEN_WIDTH * 3 // 4, MEJA_Y_POS)) # GANTI DAGING JADI KUCING
# ==============================================================

INGREDIENT_BUTTONS = {
    'ikan': {'image': ikan_btn_img, 'rect': ikan_btn_rect, 'scale': 1.0},
    'susu': {'image': susu_btn_img, 'rect': susu_btn_rect, 'scale': 1.0},
    'kucing': {'image': kucing_btn_img, 'rect': kucing_btn_rect, 'scale': 1.0} # GANTI DAGING JADI KUCING
}


# --- Fungsi Generasi Resep Baru ---
def generate_new_recipe():
    global current_recipe, prepared_ingredients, recipe_level
    prepared_ingredients = []
    
    if skor >= 200: recipe_level = 2
    elif skor >= 80: recipe_level = 1
    else: recipe_level = 0
    
    recipe_length = RECIPE_LENGTHS[recipe_level]
    current_recipe = [random.choice(ALL_INGREDIENTS) for _ in range(recipe_length)]
    
    # Animasi kucing pelanggan dihapus

# --- Fungsi Reset Game ---
def reset_game():
    global skor, nyawa, start_time, game_state, current_recipe, prepared_ingredients, recipe_level
    global overlay_alpha, final_text_alpha, current_time, star_particles
    skor = 0
    nyawa = MAX_NYAWA
    start_time = time.time()
    current_time = GAME_DURATION
    generate_new_recipe()
    game_state = "game"
    overlay_alpha = 0
    final_text_alpha = 0
    star_particles = []
    recipe_level = 0

# --- Fungsi untuk membuat Surface semi-transparan ---
def draw_panel(rect, color):
    panel = pygame.Surface(rect.size, pygame.SRCALPHA)
    panel.fill(color)
    screen.blit(panel, rect.topleft)

# --- Game Loop Utama ---
running = True
while running:
    global_tick += 1 
    mouse_pos = pygame.mouse.get_pos()

    # --- 1. Event Handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_state == "menu":
                if tombol_mulai_rect.collidepoint(event.pos):
                    reset_game()
                if tombol_pengaturan_rect.collidepoint(event.pos):
                    game_state = "settings" 
                    
            elif game_state == "settings":
                if tombol_kembali_rect.collidepoint(event.pos):
                    game_state = "menu" 

            elif game_state == "game":
                for ingredient_name, data in INGREDIENT_BUTTONS.items():
                    if data['rect'].collidepoint(event.pos):
                        prepared_ingredients.append(ingredient_name)
                        data['scale'] = 1.3 
                        
                        is_correct_so_far = True
                        for i in range(len(prepared_ingredients)):
                            if i >= len(current_recipe) or prepared_ingredients[i] != current_recipe[i]:
                                is_correct_so_far = False
                                break
                        
                        if not is_correct_so_far:
                            nyawa -= 1
                            prepared_ingredients = []
                            if nyawa <= 0:
                                game_state = "game_over"
                            break
                        
                        if len(prepared_ingredients) == len(current_recipe):
                            if prepared_ingredients == current_recipe:
                                skor += 10 + (len(current_recipe) * 5)
                                for _ in range(10): 
                                    star_particles.append([
                                        random.randint(UI_RESEP_PANEL.left, UI_RESEP_PANEL.right),
                                        random.randint(UI_RESEP_PANEL.top, UI_RESEP_PANEL.bottom),
                                        random.randint(40, 60),
                                        random.uniform(-1, 1),
                                        random.uniform(-2, -0.5)
                                    ])
                                generate_new_recipe()
                            else:
                                nyawa -= 1
                                prepared_ingredients = []
                                if nyawa <= 0:
                                    game_state = "game_over"
                            break

            elif game_state in ["game_over", "winner"]:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    game_state = "menu"

    # --- 2. Game Logic (Update State) ---
    if game_state == "game":
        current_time = GAME_DURATION - int(time.time() - start_time)
        if current_time <= 0 and game_state == "game":
            current_time = 0
            game_state = "game_over"
        
        for ingredient_name, data in INGREDIENT_BUTTONS.items():
            if data['scale'] > 1.0:
                data['scale'] -= 0.05
            else:
                data['scale'] = 1.0
        
        # Animasi kucing pelanggan dihapus
        
        for star in star_particles[:]:
            star[0] += star[3] 
            star[1] += star[4] 
            star[2] -= 1 
            if star[2] <= 0:
                star_particles.remove(star)

    elif game_state in ["game_over", "winner"]:
        if overlay_alpha < 150: overlay_alpha += 5
        if final_text_alpha < 255: final_text_alpha += 5

    # --- 3. Rendering (Menggambar ke Layar) ---
    screen.fill(WARNA_HITAM)
    
    denyut_judul = 1.0 + (abs(math.sin(global_tick * 0.05)) * 0.05)
    denyut_tombol = 1.0 + (abs(math.sin(global_tick * 0.08)) * 0.03)

    if game_state == "menu":
        screen.blit(bg_menu_img, (0, 0))
        
        judul_surf = font_judul.render("Kucing Dapur", True, WARNA_TEKS_JUDUL)
        judul_scaled = pygame.transform.scale(judul_surf, (int(judul_surf.get_width() * denyut_judul), int(judul_surf.get_height() * denyut_judul)))
        judul_shadow_surf = font_judul.render("Kucing Dapur", True, WARNA_BAYANGAN_TEKS)
        judul_shadow_scaled = pygame.transform.scale(judul_shadow_surf, (int(judul_surf.get_width() * denyut_judul), int(judul_surf.get_height() * denyut_judul)))
        screen.blit(judul_shadow_scaled, judul_shadow_scaled.get_rect(center=(SCREEN_WIDTH // 2 + 3, SCREEN_HEIGHT * 0.3 + 3)))
        screen.blit(judul_scaled, judul_scaled.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 0.3)))

        warna_mulai = WARNA_TEKS_TOMBOL_HOVER if 'tombol_mulai_rect' in locals() and tombol_mulai_rect.collidepoint(mouse_pos) else WARNA_TEKS_TOMBOL
        tombol_mulai_rect = draw_text_with_shadow("Mulai Masak!", font_tombol, warna_mulai, WARNA_BAYANGAN_TEKS, SCREEN_WIDTH // 2, SCREEN_HEIGHT * 0.7, center=True)
        
        warna_pengaturan = WARNA_TEKS_TOMBOL_HOVER if 'tombol_pengaturan_rect' in locals() and tombol_pengaturan_rect.collidepoint(mouse_pos) else WARNA_TEKS_TOMBOL
        tombol_pengaturan_rect = draw_text_with_shadow("Pengaturan", font_tombol, warna_pengaturan, WARNA_BAYANGAN_TEKS, SCREEN_WIDTH // 2, SCREEN_HEIGHT * 0.8, center=True)

    elif game_state == "settings":
        screen.blit(bg_menu_img, (0, 0))
        draw_panel(screen.get_rect(), (0,0,0,150))
        draw_text_with_shadow("PENGATURAN", font_judul, WARNA_TEKS_TOMBOL_HOVER, WARNA_BAYANGAN_TEKS, SCREEN_WIDTH // 2, SCREEN_HEIGHT * 0.3, center=True)
        draw_text_with_shadow("(Belum ada isi, wkwk)", font_ui_resep, WARNA_PUTIH, WARNA_BAYANGAN_TEKS, SCREEN_WIDTH // 2, SCREEN_HEIGHT * 0.45, center=True)
        warna_kembali = WARNA_TEKS_TOMBOL_HOVER if 'tombol_kembali_rect' in locals() and tombol_kembali_rect.collidepoint(mouse_pos) else WARNA_PUTIH
        tombol_kembali_rect = draw_text_with_shadow("Kembali", font_tombol, warna_kembali, WARNA_BAYANGAN_TEKS, SCREEN_WIDTH // 2, SCREEN_HEIGHT * 0.7, center=True)

    elif game_state == "game":
        screen.blit(bg_dapur_img, (0, 0))

        # Gambar Panel UI
        draw_panel(UI_HEADER_PANEL, WARNA_PANEL_UI)
        draw_panel(UI_RESEP_PANEL, WARNA_PANEL_UI)
        draw_panel(UI_MASAK_PANEL, WARNA_PANEL_UI)
        
        # Animasi Kucing Pelanggan DIHAPUS

        # Tampilkan Resep (BERBARIS RAPI)
        draw_text_with_shadow("Pesanan:", font_ui_resep, WARNA_TEKS_GAME, WARNA_BAYANGAN_TEKS, UI_RESEP_PANEL.x + 20, UI_RESEP_PANEL.y + 10)
        FIXED_SLOT_WIDTH = 70 # Jarak tetap 70px per slot
        resep_start_x = UI_RESEP_PANEL.x + 30 # Posisi X awal slot
        resep_slot_y = UI_RESEP_PANEL.centery + 15 # Posisi Y di tengah panel
        
        for i, ingredient in enumerate(current_recipe):
            if ingredient in ITEM_IMAGES: 
                item_img = ITEM_IMAGES[ingredient]
                item_x_pos = resep_start_x + (i * FIXED_SLOT_WIDTH) + (FIXED_SLOT_WIDTH // 2)
                item_rect = item_img.get_rect(center=(item_x_pos, resep_slot_y))
                screen.blit(item_img, item_rect)

        # Tampilkan Bahan yang sudah di-prepare (BERBARIS RAPI)
        draw_text_with_shadow("Kamu Masak:", font_ui_resep, WARNA_TEKS_GAME, WARNA_BAYANGAN_TEKS, UI_MASAK_PANEL.x + 20, UI_MASAK_PANEL.y + 10)
        prepare_start_x = UI_MASAK_PANEL.x + 30
        prepare_slot_y = UI_MASAK_PANEL.centery + 15
        
        for i, ingredient in enumerate(prepared_ingredients):
            if ingredient in ITEM_IMAGES: 
                item_img = ITEM_IMAGES[ingredient]
                item_x_pos = prepare_start_x + (i * FIXED_SLOT_WIDTH) + (FIXED_SLOT_WIDTH // 2)
                item_rect = item_img.get_rect(center=(item_x_pos, prepare_slot_y))
                screen.blit(item_img, item_rect)
        
        # Gambar Tombol Bahan (dengan animasi pop)
        for ingredient_name, data in INGREDIENT_BUTTONS.items():
            img_to_draw = data['image']
            current_rect = data['rect'].copy() 
            if data['scale'] > 1.0:
                img_to_draw = pygame.transform.scale(img_to_draw, (int(data['image'].get_width() * data['scale']), int(data['image'].get_height() * data['scale'])))
                current_rect = img_to_draw.get_rect(center=data['rect'].center)
            screen.blit(img_to_draw, current_rect)

        # Tampilkan Skor, Nyawa, Timer (di panel header)
        draw_text_with_shadow(f"Skor: {skor}", font_ui_header, WARNA_TEKS_GAME, WARNA_BAYANGAN_TEKS, 20, 20)
        draw_text_with_shadow(f"Nyawa: {nyawa}", font_ui_header, WARNA_MERAH_DARAH, WARNA_BAYANGAN_TEKS, 250, 20)
        minutes = current_time // 60
        seconds = current_time % 60
        draw_text_with_shadow(f"Waktu: {minutes:02}:{seconds:02}", font_ui_header, WARNA_TEKS_GAME, WARNA_BAYANGAN_TEKS, 450, 20)
        
        # Gambar Animasi Bintang
        for star in star_particles:
            pygame.draw.circle(screen, WARNA_KUNING_EMAS, (star[0], star[1]), star[2] // 10)

    elif game_state in ["game_over", "winner"]:
        screen.blit(bg_dapur_img, (0,0))
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, overlay_alpha))
        screen.blit(overlay, (0, 0))

        if nyawa <= 0:
            final_text = "GAME OVER!"
            final_color = WARNA_MERAH_DARAH
        else:
            final_text = "WAKTU HABIS!"
            final_color = WARNA_HIJAU_CERAH
        
        text_surf = font_game_over.render(final_text, True, final_color)
        text_surf.set_alpha(final_text_alpha)
        screen.blit(text_surf, text_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)))
        
        skor_surf = font_tombol.render(f"Skor Akhir: {skor}", True, WARNA_PUTIH)
        skor_surf.set_alpha(final_text_alpha)
        screen.blit(skor_surf, skor_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30)))
        
        menu_surf = font_tombol.render("Klik untuk ke Menu", True, WARNA_PUTIH)
        menu_surf.set_alpha(final_text_alpha)
        screen.blit(menu_surf, menu_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100)))

    # --- 4. Update Layar ---
    pygame.display.flip()
    
    # --- 5. Atur FPS ---
    clock.tick(FPS)

pygame.quit()
sys.exit()