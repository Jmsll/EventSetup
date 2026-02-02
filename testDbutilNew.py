from eventSetup.utils.dbutilNew import create_table,insert_record,delete_one_record,update_one_record,query_one,query_all

create_table()
insert_record("Adm",True,False,3)
delete_one_record("Tom")
update_one_record("Jerry",True,True,3)
insert_record("Jas",True,False,1)
query_all()
query_one("Jerry")