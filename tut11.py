fruits_list=['apple','orange','banana']
def changefruits(lst):
    lst[1]="stawberry"

def main():
    print('before function call list of fruits',fruits_lists)
    changefruits(fruits_list)
    print('after function call list of fruits',fruits_list)
    if __name__=="__main__":
        return()