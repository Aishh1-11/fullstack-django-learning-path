from json import load

file_path = "C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\json_works\\companies.json"

fr = open(file_path,"r")

companies = load(fr)

all_company_names = [cm.get("name") for cm in companies]

# print(all_company_names)


#display companies where employess greater than 15000

employees_gt = [ cm.get("name") for cm in companies if cm.get("employees")>15000]
# print(employees_gt)

#display companies founded after 1991

companies_after_91 = [ cm.get("name") for cm in companies if cm.get("founded")>1991]
# print(companies_after_91)


#employee count
emp_count = {cm.get("name"):cm.get("employees") for cm in companies}
print(emp_count)


#key as company name and value as product count
product_count = {cm.get("name"):len(cm.get("products"))  for cm in companies}
# print(product_count)

#company of prdct tiktok

[print(cm.get("name")) for cm in companies if "TikTok" in cm.get("products")]



