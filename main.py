def clean_heartrate_data(data: list) -> tuple:
    clean_data = []
    removed_values = []

    for item in data:
        item = item.strip()
        if item.isdigit():
            clean_data.append(int(item))
        else:
            removed_values.append(item)
    return (clean_data, removed_values)

'''def clean_heartrate_data(data: list) -> tuple:
    for e in data:
        # to check if my daya is malforned (empty strings or 'NO DATA')
        if e != '':
        # type case val into an int
            new_val = int(e.strip())
            print(new_val)
    return e'''

# This funciton takes one argument: data, with the data type of list being specified, and the output being a tuple.
# The clean_data and removed_values lists are made pre-emptively.
# A `for` loop is made, since we are iterating over numerical data.
# The above function uses strip() to first remove the \n line separator in the original text documents.
# The isdigit() function then assigns all variables that are digits to the clean_data list.
# The `else` loop appends all non-digit values to the removed_values list.


def average(data: list) -> float:
    total = 0
    for item in data:
        total += int(item)
    average = total / len(data)
    return round(average, 2)
# The above function starts the `total` counter at 0, allowing the items in the data to be added together.
# The += operator adds the items to the `total`, which are first converted into integers.
# The `average`` is made as a variable equal to `total`` divided by the number of data items.
# The function then returns the average, rounded to two decimal points. The output will be a float.


def median(data: list) -> float:
    sorted_data = sorted(data)
    mid = len(sorted_data) // 2
    if len(sorted_data) % 2 == 0:
        median_data = (sorted_data[mid - 1] + sorted_data[mid]) / 2
    else:
        median_data = sorted_data[mid]
    return round(median_data, 2)
# This function will show the median for each of the relevant text files.
# The variable `sorted_data`` takes data that has been sorted using the `sorted()` function.
# The variable `mid` is assigned the length of sorted data divided by 2 using integer division.
# An if/else loop is started, where the `if` condition is in the event that len(sorted_data) has a remainder of 0 after modulo division.
# If so, median_data takes the input of `mid` -1 of sorted data + the `mid` of sorted data, dividing the sum by 2.
    # This divides the dataset into two even halves, in the event that the data had an even number of values,
    # ... and calculates the average between these two.
# Otherwise, median_data will simply perform the operation of `sorted_data[mid]`.
    # This identifies a single datapoint exactly in the middle of the dataset.
# The resulting output is the median, rounded to two decimal points.


def range(data: list) -> float:
    numeric_data = [float(x) for x in data]
    sorted_data = sorted(numeric_data)
    range_data = sorted_data[-1] - sorted_data[0]
    return round(range_data, 2)
# This range function takes a single argument of `data`, in the form of a list.
# The variables of numeric_data, sorted_data and range_data are created.
    # `numeric_data` extracts the values in list.
    # `sorted_data` sorts the data from the previous list.
    # `range_data` takes the [0] index object (leftmost) and subtracts it from the rightmost index object ([-1], the largest).
# THe model then returns the rounded range, rounded ot two decimal points.


def rolling_avg(data: list, k: int) -> float:
    pass
# I admittedly did not attempt this.

def run(file: str):
    data = []

    with open(file) as f:
        lines = f.readlines()
    
    for line in lines:
        data.append(line)
   

    # Use `clean_heartrate_data` to clean the data and remove invalid entries
    cleaned_list, removed_values = clean_heartrate_data(data)

    for item in removed_values:
        print(f'Removed invalid value: {item}')
    # This prints the removed values in the terminal, preceded by the string 'Removed invalid value: '.
    
    for item in cleaned_list:
        print(f'Cleaned value: {item}')
     # This prints the cleaned values in the terminal, preceded by the string 'Cleaned value: '

    # calculate the average, median, and range of this file using the functions you've wrote
    avg = average(cleaned_list)
    med = median(cleaned_list)
    rng = range(cleaned_list)

    # print out your data quality measure to the console
    print('Average = ', avg)
    print('Median = ', med)
    print('Range = ', rng)

    # print out your descriptive statistics to the console

if __name__ == "__main__":
    run("data/phase0.txt")
    run("data/phase1.txt")
    run("data/phase2.txt")
    run("data/phase3.txt")
