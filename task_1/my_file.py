import datetime

def oops():

    raise IndexError("Спроба доступу до неіснуючого індексу!")


def log_error(error_message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("error_log.txt", "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] ПОМИЛКА: {error_message}\n")


def catcher():
    try:
        print("Виконуємо oops()")
        oops()
    except Exception as e:

        error_info = f"{type(e).__name__}: {e}"
        print(f"Сталася помилка! Деталі записано в 'error_log.txt'.")


        log_error(error_info)
    finally:
        print("Програма завершила спробу виконання.")


if __name__ == "__main__":
    catcher()