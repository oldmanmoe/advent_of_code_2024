file_path = "Day 2/day2_input.txt"

try:
    with open(file_path, "r",encoding="utf-8") as file:
        lines = file.readlines()
except FileNotFoundError:
    print("File Not Found!")
except Exception as e:
    print(f"An error has occured: {e}")
        
        
list_of_lists = []

for line in lines:
    sublist = line.split()
    str_to_int_sublist = list(map(int, sublist))
    list_of_lists.append(str_to_int_sublist)
    
    
def report_increment_search(list_of_reports):
    safe_count = 0
    unsafe_count = 0
    
    for report in list_of_reports:
        report_is_safe = True
        print("========== New Report ==========")
        print(f"Report List: {report}")
        is_increasing = all(next > current for current, next in zip(report, report[1:]))
        is_decreasing = all(next < current for current, next in zip(report, report[1:]))
        
        
        if is_increasing:
            for current, next in zip(report, report[1:]):
                if next > (current + 3):
                    print(f"Too large of a increase between {current} and {next}")
                    report_is_safe = False
                    unsafe_count += 1
                    break
            if report_is_safe:
                safe_count += 1
            
            
        elif is_decreasing:
            for current, next in zip(report, report[1:]):
                if next < (current - 3):
                    print(f"Too large of a decrease between {current} and {next}")
                    report_is_safe = False
                    unsafe_count += 1
                    break
            if report_is_safe:
                safe_count += 1
            
        
        else:
            unsafe_count += 1
            print(f"lol wat this is mixed")   
        
        print(f"Safe Count = {safe_count}\nUnsafe Count = {unsafe_count}")
        
        
        
        
        
report_increment_search(list_of_lists)
    
    