import streamlit as st
import random
import time
import matplotlib.pyplot as plt

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Algorithmic Data Visualizer", layout="wide")
st.title(" Algorithmic Data Visualizer")
st.write("Visually track sorting and searching algorithms step-by-step to see how they process data.")

# --- CONTROL PANEL SIDEBAR ---
st.sidebar.header("Configuration Panel")

# 1. Choose Main Mode
mode = st.sidebar.radio("Select Mode", ["Sorting Algorithms", "Searching Algorithms"])

# 2. Algorithm Dropdowns based on Mode
if mode == "Sorting Algorithms":
    algo_choice = st.sidebar.selectbox("Choose Sorting Algorithm", ["Bubble Sort", "Selection Sort"])
    target_value = None
else:
    algo_choice = st.sidebar.selectbox("Choose Searching Algorithm", ["Linear Search", "Binary Search"])
    target_value = st.sidebar.number_input("Target Number to Find", min_value=10, max_value=100, value=50)

# 3. Size and Speed sliders
array_size = st.sidebar.slider("Array Size", min_value=10, max_value=50, value=25, step=5)
speed = st.sidebar.slider("Animation Delay (Seconds)", min_value=0.01, max_value=0.5, value=0.1, step=0.05)

# --- INITIALIZE DATA STATE ---
if "array" not in st.session_state or len(st.session_state.array) != array_size:
    st.session_state.array = [random.randint(10, 100) for _ in range(array_size)]

# Action buttons
col1, col2 = st.sidebar.columns(2)
with col1:
    if st.button("🔄 Generate New Data"):
        st.session_state.array = [random.randint(10, 100) for _ in range(array_size)]
with col2:
    start_algo = st.button("🚀 Start App")

# --- VISUALIZATION FUNCTION ---
chart_placeholder = st.empty()

def draw_bars(arr, highlights={}):
    """Draws a bar chart. Highlights specific index points with names/colors."""
    fig, ax = plt.subplots(figsize=(10, 4))
    colors = []
    
    for idx in range(len(arr)):
        if idx in highlights:
            colors.append(highlights[idx])  # Highlight point color
        else:
            colors.append("#3498db")        # Default Blue
            
    bars = ax.bar(range(len(arr)), arr, color=colors, edgecolor="black")
    
    # Add text indicators on top of columns for search pointers (low, mid, high)
    for idx, color in highlights.items():
        if idx < len(arr):
            if color == "#e67e22": # Orange for Low
                ax.text(idx, arr[idx] + 2, 'L', ha='center', va='bottom', color='#e67e22', fontweight='bold')
            elif color == "#9b59b6": # Purple for High
                ax.text(idx, arr[idx] + 2, 'H', ha='center', va='bottom', color='#9b59b6', fontweight='bold')
            elif color == "#f1c40f": # Yellow for Mid/Current
                ax.text(idx, arr[idx] + 2, 'M', ha='center', va='bottom', color='#f1c40f', fontweight='bold')

    ax.set_xlim(-1, len(arr))
    ax.set_ylim(0, max(arr) + 15)
    ax.set_axis_off()
    plt.tight_layout()
    chart_placeholder.pyplot(fig)
    plt.close(fig)

# Show current array initially
# NOTE: Binary Search requires a sorted array to work, so we auto-sort it visually for searching modes
working_arr = list(st.session_state.array)
if mode == "Searching Algorithms":
    working_arr.sort()

draw_bars(working_arr)

# --- SORTING LOGIC ---
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            draw_bars(arr, highlights={j: "#f1c40f", j+1: "#f1c40f"})
            time.sleep(speed)
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                draw_bars(arr, highlights={j: "#e74c3c", j+1: "#e74c3c"})
                time.sleep(speed)
    draw_bars(arr, highlights={k: "#2ecc71" for k in range(len(arr))})

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            draw_bars(arr, highlights={j: "#f1c40f", min_idx: "#e74c3c"})
            time.sleep(speed)
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        draw_bars(arr, highlights={i: "#2ecc71", min_idx: "#2ecc71"})
        time.sleep(speed)
    draw_bars(arr, highlights={k: "#2ecc71" for k in range(len(arr))})

# --- SEARCHING LOGIC ---
def linear_search(arr, target):
    found_idx = -1
    for i in range(len(arr)):
        # Highlight current index being scanned in Yellow
        draw_bars(arr, highlights={i: "#f1c40f"})
        time.sleep(speed)
        
        if arr[i] == target:
            found_idx = i
            break
            
    if found_idx != -1:
        draw_bars(arr, highlights={found_idx: "#2ecc71"}) # Green if found
        st.success(f"Element {target} found at index {found_idx}!")
    else:
        draw_bars(arr, highlights={k: "#e74c3c" for k in range(len(arr))}) # Red if completely missing
        st.error(f"Element {target} not found in the array.")

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    found_idx = -1
    
    while low <= high:
        mid = (low + high) // 2
        
        # Color coding: Low=Orange, High=Purple, Mid=Yellow
        draw_bars(arr, highlights={low: "#e67e22", high: "#9b59b6", mid: "#f1c40f"})
        time.sleep(speed * 2) # Giving slightly more time to view step splits
        
        if arr[mid] == target:
            found_idx = mid
            break
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
            
    if found_idx != -1:
        draw_bars(arr, highlights={found_idx: "#2ecc71"})
        st.success(f"Element {target} found at index {found_idx} using Binary Search!")
    else:
        draw_bars(arr, highlights={k: "#e74c3c" for k in range(len(arr))})
        st.error(f"Element {target} not found in the sorted array.")

# --- EXECUTION SYSTEM ---
if start_algo:
    st.info(f"Running {algo_choice}...")
    
    if mode == "Sorting Algorithms":
        if algo_choice == "Bubble Sort":
            bubble_sort(working_arr)
        elif algo_choice == "Selection Sort":
            selection_sort(working_arr)
    else:
        if algo_choice == "Linear Search":
            linear_search(working_arr, target_value)
        elif algo_choice == "Binary Search":
            binary_search(working_arr, target_value)