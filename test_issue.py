#!/usr/bin/env python3
"""
Test script to verify issue #6033 (T-SQL OPTION MAXRECURSION on UPDATE)
Run with: python test_issue.py
"""

def test_import():
    """Test that sqlglot imports correctly"""
    try:
        import sqlglot
        print(f"✅ sqlglot v{sqlglot.__version__} imported successfully")
        return sqlglot
    except ImportError as e:
        print(f"❌ Failed to import sqlglot: {e}")
        return None

def test_issue_reproduction(sqlglot):
    """Test that we can reproduce issue #6033"""
    sql = """
    UPDATE employees 
    SET salary = salary * 1.1 
    WHERE department = 'Engineering'
    OPTION (MAXRECURSION 100)
    """
    
    try:
        result = sqlglot.parse_one(sql, dialect="tsql")
        print("❌ Issue not reproduced - parsed successfully (fix might already be applied?)")
        print(f"   Result: {result.sql(dialect='tsql')}")
        return False
    except Exception as e:
        print(f"✅ Issue reproduced correctly: {e}")
        return True

def main():
    print("=" * 60)
    print("Testing Issue #6033: T-SQL OPTION MAXRECURSION on UPDATE")
    print("=" * 60)
    
    sqlglot = test_import()
    if sqlglot:
        test_issue_reproduction(sqlglot)
    
    print("=" * 60)

if __name__ == "__main__":
    main()
