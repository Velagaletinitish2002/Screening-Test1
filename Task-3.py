def generate_odd_series(n):
   
    limit = n if n % 2 != 0 else n - 1
    result = []
    for i in range(limit):
        result.append(2 * i + 1) 
    return result

if __name__ == "__main__":
    a = int(input("Enter a number: "))
    series = generate_odd_series(a)
    print("Output:", ", ".join(map(str, series)))
