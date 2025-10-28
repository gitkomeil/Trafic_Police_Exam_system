import pytest
from unittest.mock import patch
from project import register_user, creat_run_exam, show_result


def test_register_user():
    all_users = {}
    count = 1
    
    inputs = [
        "testuser",    
        "password1",   
        "09123456789",  
        "1234567890"    
    ]
    
    with patch("builtins.input", side_effect=inputs):
        updated_users = register_user(count, all_users)
        
    assert "1" in updated_users
    assert updated_users["1"]["User"] == "testuser"
    assert updated_users["1"]["Pass"] == "password1"
    assert updated_users["1"]["Ph"] == "09123456789"
    assert updated_users["1"]["ID"] == "1234567890"


def test_creat_run_exam():
    scores = {}
    user_id = "1234567890"
    
    answers = ["B","C","C","B","B","A","B","B","B","C",
               "B","B","B","B","B","B","B","B","A","B"]
    
    with patch("builtins.input", side_effect=answers):
        new_scores, score = creat_run_exam(user_id, scores)
    
    assert user_id in scores
    assert new_scores[user_id] == 20
    assert score == 20


def test_show_result(capsys):
    scores = {"1234567890": 15}
    inputs = ["1234567890"]
    
    with patch("builtins.input", side_effect=inputs):
        show_result(scores)
    
    captured = capsys.readouterr()
    assert "15" in captured.out
