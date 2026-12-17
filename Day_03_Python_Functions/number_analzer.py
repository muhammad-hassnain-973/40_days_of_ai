# def analyze_number(number):
#     if not number:
#         return None
#     container_dict={}
#     for i in number:
#         if i<0:
#             container_dict['negative'] = container_dict.get('negative', 0) + 1
#         elif i>0:
#             container_dict['positive']=container_dict.get('positive',0)+1
#         elif i==0:
#             container_dict['zero']=container_dict.get('zero',0)+1
#         if i>0 and i%2==0:
#             container_dict['even_positive']=container_dict.get('even_positive',0)+1
#         if i>0 and i%2!=0:
#             container_dict['odd_positive']=container_dict.get('odd_positive',0)+1
#         if i<0 and i%2==0:
#             container_dict['even_negative']=container_dict.get('even_negative',0)+1
#         if i<0 and i%2!=0:
#           container_dict['odd_negative']=container_dict.get('odd_negative',0)+1
#         if i>i+1:
#             container_dict['largest']=container_dict.get('largest',0)+1
#         if i<i+1:
#             container_dict['smallest']=container_dict.get('smallest',0)+1
#     return container_dict
# num_list=(1,-4,8,6,8,0)
# print(analyze_number(num_list))

'''
Separate positive, negative, and zero values.
Find positive even numbers.
Find negative odd numbers.
Calculate the sum of all positive numbers.
Find the largest and smallest number.
Handle an empty list without crashing.
You must use at least one loop and one list comprehension.
'''
def analyze_number(numbers):
    # Initialize the results dictionary with safe default values
    # This guarantees the function handles an empty list without crashing
    global_dict = {
        'positive': 0, 'negative': 0, 'zero': 0,
        'even_positive': 0, 'odd_negative': 0,
        'sum_positive': 0, 'largest': None, 'smallest': None
    }
    
    if not numbers:
        return global_dict

    # 1. Separate positive, negative, and zero values using list comprehensions
    positive = [i for i in numbers if i > 0]
    negative = [i for i in numbers if i < 0]
    zero = [i for i in numbers if i == 0]
    
    global_dict['positive'] = len(positive)
    global_dict['negative'] = len(negative)
    global_dict['zero'] = len(zero)

    # 2. Find positive even numbers (List Comprehension)
    even_positive = [i for i in positive if i % 2 == 0]
    global_dict['even_positive'] = len(even_positive)

    # 3. Find negative odd numbers (List Comprehension)
    odd_negative = [i for i in negative if i % 2 != 0]
    global_dict['odd_negative'] = len(odd_negative)

    # 4. Calculate the sum of all positive numbers using a loop (No built-in sum())
    total = 0
    for i in positive:
        total += i
    global_dict['sum_positive'] = total

    # 5. Find the largest and smallest number safely
    global_dict['largest'] = max(numbers)
    global_dict['smallest'] = min(numbers)

    return global_dict

# --- Test Cases ---
print("Test with numbers:", analyze_number([1, -4, 8, 6, -3, 0]))
print("Test with empty list:", analyze_number([]))
