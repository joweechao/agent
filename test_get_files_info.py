from functions.get_files_info import get_files_info

def test(working_dir, dir):
    results = get_files_info(working_dir, dir)
    if dir == '.':
        print("Result for current directory:")
    else:
        print(f"Result for '{dir}' directory:")
    if isinstance(results, str):
        print(results)
    elif isinstance(results, list):
        for string in results:
            print(string)

test("calculator", ".")
test("calculator", "pkg")
test("calculator", "/bin")
test("calculator", "../")