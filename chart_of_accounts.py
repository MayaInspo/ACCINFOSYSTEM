chart_of_accounts = {
    1000:{
        "Name":"Cash",
        "classification":"Asset",
        "normal_balance": "Debit"
    },
    1100:{
        "Name":"accounts_receivable",
        "classification":"Asset",
        "normal_balance": "Debit"
    },
    2000:{
        "Name":"accounts_payable",
        "classification":"Liability",
        "normal_balance": "Credit"
    },
    4000:{
        "Name":"sales_revenue",
        "classification":"Revenue",
        "normal_balance": "Credit"
    },
    5000:{
        "Name":"wages_expense",
        "classification":"Expense",
        "normal_balance": "Debit"
    }

}
print(chart_of_accounts[4000]["classification"])