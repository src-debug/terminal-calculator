import sys
from calculator import Calculator


def print_banner():
    print("""
    ╔═══════════════════════════════════════╗
    ║       PYTHON CALCULATOR PRO           ║
    ║   Type 'help' for commands, 'q' to    ║
    ║              quit                     ║
    ╚═══════════════════════════════════════╝
    """)


def print_help():
    print("""
Commands:
  help        Show this help message
  history     Show last 10 calculations
  stats       Show usage statistics
  clear       Clear history
  gui         Launch Streamlit GUI
  q / quit    Exit calculator

Operations:
  +  -  *  /  //  %  **

Functions:
  sin(x)  cos(x)  tan(x)  sqrt(x)
  log(x)  ln(x)   abs(x)  factorial(x)
  rad(x)  deg(x)

Constants:
  pi  e

Examples:
  2 + 2 * 5
  sin(pi / 2)
  sqrt(16) + log(100)
    """)


def main():
    calc = Calculator()
    print_banner()
    
    while True:
        try:
            user_input = input("\n  calc > ").strip()
            
            if not user_input:
                continue
                
            if user_input.lower() in ('q', 'quit', 'exit'):
                print("\nGoodbye! 👋")
                sys.exit(0)
                
            elif user_input.lower() == 'help':
                print_help()
                
            elif user_input.lower() == 'history':
                history = calc.get_history()
                if not history:
                    print("No history yet.")
                else:
                    print("\n  --- History ---")
                    for item in history:
                        status = "✓" if item.success else "✗"
                        print(f"  [{status}] {item.timestamp} | {item.expression} = {item.result}")
                        
            elif user_input.lower() == 'stats':
                stats = calc.get_stats()
                print(f"\n  Total: {stats['total']}")
                print(f"  Successful: {stats['successful']}")
                print(f"  Failed: {stats['failed']}")
                
            elif user_input.lower() == 'clear':
                calc.clear_history()
                print("History cleared.")
                
            elif user_input.lower() == 'gui':
                print("Launching Streamlit GUI...")
                import subprocess
                subprocess.run(["streamlit", "run", "app.py"])
                
            else:
                result = calc.evaluate(user_input)
                print(f"  = {result}")
                
        except KeyboardInterrupt:
            print("\nUse 'q' to quit.")
        except EOFError:
            break


if __name__ == "__main__":
    main()