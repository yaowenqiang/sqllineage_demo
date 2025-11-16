from sqllineage.runner import LineageRunner
from icecream import ic


def main():
    sql = "insert into db1.table11 select * from db2.table21 union select * from db2.table22;"
    sql += "insert into db3.table3 select * from db1.table11 join db1.table12;"
    result = LineageRunner(sql)
    print(result)


if __name__ == "__main__":
    main()

