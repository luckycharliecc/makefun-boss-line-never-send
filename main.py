import os

def get_line():
    # One bank detail only: the shop's three model dogs weigh
    # 9, 7 and 3.5 jin, so one coat photo is never one photo.
    return "One product photo, you said; I shot the same coat on 9, 7 and 3.5 jin of dog — next time say which sister is the model."

def main():
    o = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(o, exist_ok=True)
    with open(o + '/entry.txt', 'w') as fh:
        fh.write(get_line())

if __name__ == '__main__':
    main()
