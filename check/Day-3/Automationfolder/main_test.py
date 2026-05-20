import browser
import loginfile
import test_data
import report

print(browser.launch_browser)
print(loginfile.log("admin","admin@123"))
print(test_data.get_test_user())
print(report.generate_report())



################################################################################
import browser
import loginfile
import test_data
import report

browser.launch_browser()
users=test_data.get_test_user()
for user in users:
    loginfile.log(user["username"],user["password"])
report.generate_report()

