#Mission 001 - Journal Entry Validator

debits_list = [8000,600]
credits_list = [6500, 2100]


def validate_journal_entry(debits, credits):
    total_debits = sum(debits)
    total_credits = sum(credits)
    if total_debits == total_credits : 
        return True
    else:
        return False
    
result = validate_journal_entry (debits_list, credits_list)
print(result)


   








