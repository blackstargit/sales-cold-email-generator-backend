# gc = gspread.oauth()

# print("auth done")
# sh = gc.open("Example spreadsheet")

# print(sh.sheet1.get("A1"))


# gc = gspread.api_key("AIzaSyAwj5FWkpm_0VIbQno9t9 - AYyb4SiNOs1g")
# SAMPLE_SPREADSHEET_ID = "1Yu85oE1xoacPtG9n_bupkWCp2fgFB5RSjVhHxmZMEls"

# sh = gc.open_by_key("1TN-LHbvFt-O1kbaU5ZyxxyucF9jsCzKjYWchN3I_Wnw")

# print(sh.sheet1.col_values(2))

import gspread

credentials = {
	"web": {
		
	}
}

gc, authorized_user = gspread.oauth_from_dict(credentials)

sh = gc.open("Example spreadsheet")

print(sh.sheet1.get('A1'))