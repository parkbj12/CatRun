import tkinter as tk
from tkinter import messagebox as msg
from tkinter import font as tkfont
from PIL import Image, ImageTk
import random

# 색상 테마
COLORS = {
    "bg_dark": "#1a1a2e",
    "bg_medium": "#16213e", 
    "accent": "#e94560",
    "accent_hover": "#ff6b6b",
    "text_light": "#eaeaea",
    "text_gold": "#ffd700",
    "ground": "#0f3460",
    "sky_gradient": "#0f3460"
}

root = tk.Tk()
root.title("🐱 미니 고양이 런")
root.configure(bg=COLORS["bg_dark"])
root.resizable(False, False)

# 메인 프레임
main_frame = tk.Frame(root, bg=COLORS["bg_dark"], padx=20, pady=15)
main_frame.pack()

# 타이틀
title_font = tkfont.Font(family="맑은 고딕", size=18, weight="bold")
title_label = tk.Label(main_frame, text="🐱 미니 고양이 런 🏃", 
                       font=title_font, bg=COLORS["bg_dark"], fg=COLORS["accent"])
title_label.pack(pady=(0, 10))

# 캔버스 컨테이너 (테두리 효과)
canvas_frame = tk.Frame(main_frame, bg=COLORS["accent"], padx=3, pady=3)
canvas_frame.pack()

canvas = tk.Canvas(canvas_frame, width=600, height=300, bg=COLORS["bg_medium"], 
                   highlightthickness=0)
canvas.pack()

# 바닥선 그리기
canvas.create_line(0, 280, 600, 280, fill=COLORS["ground"], width=3)
canvas.create_rectangle(0, 280, 600, 300, fill=COLORS["ground"], outline="")

canvas.focus_set()

game_running = True
game_over_text = None

score = 0
score_label = None

base_speed = 5
base_spawn_interval = 2000

# 이미지 로드 (흰색 배경을 투명하게 변환)
def load_transparent_image(path, size):
    img = Image.open(path).convert("RGBA")
    img = img.resize(size, Image.Resampling.LANCZOS)
    
    # 흰색 배경을 투명하게 만들기
    datas = img.getdata()
    new_data = []
    for item in datas:
        # 흰색 또는 거의 흰색인 픽셀을 투명하게 (R, G, B가 모두 240 이상)
        if item[0] > 240 and item[1] > 240 and item[2] > 240:
            new_data.append((255, 255, 255, 0))  # 투명
        else:
            new_data.append(item)
    img.putdata(new_data)
    
    return ImageTk.PhotoImage(img)

dino_img = load_transparent_image("dino.png", (40, 40))
try:
    dino_duck_img = load_transparent_image("dino_duck.png", (40, 40))
except:
    dino_duck_img = dino_img
obstacle_img = load_transparent_image("obstacle.png", (30, 40))

dino = canvas.create_image(70, 250, image=dino_img)

is_jumping = False
is_ducking = False
jump_speed = -15
gravity = 1
velocity = 0

obstacles = []

def get_speed():
    speed_increase = (score // 10) * 2
    return base_speed + speed_increase

def get_spawn_interval():
    interval_decrease = (score // 10) * 50
    new_interval = base_spawn_interval - interval_decrease
    return max(1000, new_interval)

def update_score():
    global score_label
    score_font = tkfont.Font(family="맑은 고딕", size=14, weight="bold")
    if score_label:
        score_label.config(text=f"⭐ 점수: {score}")
    else:
        score_label = tk.Label(main_frame, text=f"⭐ 점수: {score}", 
                              font=score_font, bg=COLORS["bg_dark"], fg=COLORS["text_gold"])
        score_label.pack(pady=(5, 0))

def increase_score():
    global score
    if game_running:
        score += 1
        update_score()
        root.after(1000, increase_score)

def restart_game():
    global score, is_jumping, is_ducking, velocity, game_running, game_over_text, obstacles
    
    game_running = True
    score = 0
    is_jumping = False
    is_ducking = False
    velocity = 0
    
    # 캔버스 초기화 및 재설정
    canvas.delete("all")
    
    # 바닥선 다시 그리기
    canvas.create_line(0, 280, 600, 280, fill=COLORS["ground"], width=3)
    canvas.create_rectangle(0, 280, 600, 300, fill=COLORS["ground"], outline="")
    
    # 공룡 다시 생성
    global dino
    dino = canvas.create_image(70, 250, image=dino_img)
    
    obstacles.clear()
    game_over_text = None
    
    update_score()
    
    spawn_obstacle()
    update()
    increase_score()

def get_max_jump_height():
    max_height = (jump_speed ** 2) / (2 * gravity)
    return max_height

def spawn_obstacle():
    global game_running
    if not game_running:
        return
    
    x = 600
    ground_y = 270
    dino_ground_y = 250
    
    max_jump_height = get_max_jump_height() / 2
    min_obstacle_y = dino_ground_y - max_jump_height + 20
    max_obstacle_y = ground_y - 20
    
    random_y = random.randint(int(min_obstacle_y), int(max_obstacle_y))
    
    obs = canvas.create_image(x+15, random_y, image=obstacle_img)
    obstacles.append(obs)
    interval = get_spawn_interval()
    root.after(interval, spawn_obstacle)

def update():
    global velocity, is_jumping, is_ducking, score, game_running, game_over_text
    
    if not game_running:
        return
    
    if is_jumping:
        canvas.move(dino, 0, velocity)
        velocity += gravity
        dino_coords = canvas.coords(dino)
        ground_y = 270
        if dino_coords[1] >= ground_y - 20:
            dy = (ground_y - 20) - dino_coords[1]
            canvas.move(dino, 0, dy)
            is_jumping = False
            velocity = 0
    
    if is_ducking and not is_jumping:
        canvas.itemconfig(dino, image=dino_duck_img)
    elif not is_ducking and not is_jumping:
        canvas.itemconfig(dino, image=dino_img)

    current_speed = get_speed()
    for obs in list(obstacles):
        canvas.move(obs, -current_speed, 0)
        obs_coords = canvas.coords(obs)
        
        if obs_coords[0] < -50:
            canvas.delete(obs)
            obstacles.remove(obs)
            continue
        
        dino_coords = canvas.coords(dino)
        ground_y = 270
        
        if is_ducking:
            dino_left = dino_coords[0] - 20
            dino_right = dino_coords[0] + 20
            dino_top = dino_coords[1] - 8
            dino_bottom = dino_coords[1] + 8
        else:
            dino_left = dino_coords[0] - 20
            dino_right = dino_coords[0] + 20
            dino_top = dino_coords[1] - 20
            dino_bottom = dino_coords[1] + 20
        
        obs_left = obs_coords[0] - 15
        obs_right = obs_coords[0] + 15
        obs_top = obs_coords[1] - 20
        obs_bottom = obs_coords[1] + 20

        if is_ducking:
            if obs_top < dino_top:
                pass
            elif not (obs_right < dino_left or
                    obs_left > dino_right or
                    obs_bottom < dino_top or
                    obs_top > dino_bottom):
                game_running = False
                game_over_text = canvas.create_text(300, 120, 
                                                   text=f"💀 게임 오버!\n⭐ 점수: {score}\n\n🔄 R 키를 눌러 재시작", 
                                                   font=("맑은 고딕", 20, "bold"), fill=COLORS["accent"], justify="center")
                return
        else:
            if not (obs_right < dino_left or
                    obs_left > dino_right or
                    obs_bottom < dino_top or
                    obs_top > dino_bottom):
                game_running = False
                game_over_text = canvas.create_text(300, 120, 
                                                   text=f"💀 게임 오버!\n⭐ 점수: {score}\n\n🔄 R 키를 눌러 재시작", 
                                                   font=("맑은 고딕", 20, "bold"), fill=COLORS["accent"], justify="center")
                return

    root.after(20, update)

def jump(event=None):
    global is_jumping, velocity
    if game_running and not is_jumping and not is_ducking:
        is_jumping = True
        velocity = jump_speed

def duck_start(event=None):
    global is_ducking
    if game_running and not is_jumping:
        is_ducking = True

def duck_stop(event=None):
    global is_ducking
    is_ducking = False

def handle_key_press(event):
    global is_ducking
    if event.keysym == "space":
        jump(event)
    elif event.keysym.lower() == "r":
        restart_game()
    elif event.keysym == "Down":
        if game_running and not is_jumping:
            is_ducking = True

def handle_key_release(event):
    global is_ducking
    if event.keysym == "Down":
        is_ducking = False

canvas.bind("<KeyPress>", handle_key_press)
canvas.bind("<KeyRelease>", handle_key_release)

# 버튼 스타일
button_font = tkfont.Font(family="맑은 고딕", size=11, weight="bold")

button_frame = tk.Frame(main_frame, bg=COLORS["bg_dark"])
button_frame.pack(pady=15)

# 커스텀 버튼 스타일
def create_styled_button(parent, text, command=None):
    btn = tk.Button(parent, text=text, command=command, 
                    font=button_font,
                    bg=COLORS["ground"],
                    fg=COLORS["text_light"],
                    activebackground=COLORS["accent"],
                    activeforeground=COLORS["text_light"],
                    relief="flat",
                    padx=20, pady=8,
                    cursor="hand2",
                    borderwidth=0)
    
    # 호버 효과
    def on_enter(e):
        btn.config(bg=COLORS["accent"])
    def on_leave(e):
        btn.config(bg=COLORS["ground"])
    
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn

jump_button = create_styled_button(button_frame, "🦘 점프 (Space)", jump)
jump_button.pack(side=tk.LEFT, padx=8)

duck_button = create_styled_button(button_frame, "⬇️ 숙이기 (Down)")
duck_button.pack(side=tk.LEFT, padx=8)
duck_button.bind("<Button-1>", duck_start)
duck_button.bind("<ButtonRelease-1>", duck_stop)

# 조작법 안내
info_font = tkfont.Font(family="맑은 고딕", size=9)
info_label = tk.Label(main_frame, text="💡 Space: 점프 | ↓: 숙이기 | R: 재시작",
                      font=info_font, bg=COLORS["bg_dark"], fg=COLORS["text_light"])
info_label.pack(pady=(0, 5))

update_score()
spawn_obstacle()
update()
increase_score()
root.mainloop()
