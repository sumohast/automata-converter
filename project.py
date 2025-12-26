from graphviz import Digraph
import xml.etree.ElementTree as ET
import os
import tkinter as tk
from tkinter import filedialog

def parse_and_convert(file_path):
    #check if the file exists
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found!")
        return

    try:
        #read and parse the XML file
        tree = ET.parse(file_path)
        root = tree.getroot()

        #List to hold transitions and final states
        transitions = []
        final_states = []
        start_state = ""
        
        #1.check exist of root tag
        states_tag = root.find('States')
        if states_tag is not None:
            #find initial state
            init_tag = states_tag.find('initialState')
            if init_tag is not None:
                start_state = init_tag.get('name')
            
            #find final states
            final_states_tag = states_tag.find('FinalStates')
            if final_states_tag is not None:
                for fs in final_states_tag.findall('finalState'):
                    final_states.append(fs.get('name'))

        #find transitions
        trans_tag = root.find('Transitions')
        if trans_tag is not None:
            for trans in trans_tag.findall('transition'):
                src = trans.get('source')
                dest = trans.get('destination')
                lbl = trans.get('label')
                transitions.append((src, lbl, dest))

        # 3. چاپ خروجی دقیقاً مشابه فرمت درخواستی پروژه
        # فرمت خروجی: <state> --> input<next_state>
        
        # قانون اول: انتقال‌ها
        for src, lbl, dest in transitions:
            print(f"<{src}> --> {lbl}<{dest}>")
            
        # قانون دوم: حالات پایانی (تبدیل به لانبدا)
        for fs in final_states:
            print(f"<{fs}> --> <lambda>")
            
        # نمایش حالت شروع 
        if start_state:
            print(f"(start=<{start_state}>)")

        # رسم نمودار
        draw_automata(transitions, final_states, start_state)

    except ET.ParseError:
        print("Error: The file is not a valid XML. Check for syntax errors.")
    except Exception as e:
        print(f"An error occurred: {e}")


def select_file():
    root = tk.Tk()
    root.withdraw() # مخفی کردن پنجره اصلی tkinter
    file_path = filedialog.askopenfilename(filetypes=[("XML files", "*.xml")])
    return file_path

def draw_automata(transitions, final_states, start_state):
    dot = Digraph(comment='Automata Graphic')
    dot.attr(rankdir='LR')  # نمایش افقی از چپ به راست

    # اضافه کردن حالت شروع (با یک فلش ورودی بدون مبدا)
    dot.node('start', label='', shape='none')
    dot.edge('start', start_state)

    # تعریف حالات
    # حالات معمولی دایره تک خطی و حالات پایانی دایره دو خطی (doublecircle) هستند
    all_states = set([t[0] for t in transitions] + [t[2] for t in transitions])
    
    for state in all_states:
        if state in final_states:
            dot.node(state, shape='doublecircle')
        else:
            dot.node(state, shape='circle')

    # اضافه کردن یال‌ها (انتقال‌ها)
    for src, lbl, dest in transitions:
        dot.edge(src, dest, label=lbl)

    # ذخیره و نمایش عکس
    dot.render('automata_output', format='png', cleanup=True)
    print("Graphic file 'automata_output.png' has been generated.")

if __name__ == "__main__":
    file_path = select_file()
    if file_path:
        parse_and_convert(file_path)
    else:
        print("No file selected!")