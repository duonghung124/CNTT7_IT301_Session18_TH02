"""Bộ kiểm tra bốn phần cho Co.opmart Promo Board CLI."""
import subprocess, sys, random
from khuyen_mai import *

def test_business():
    a=make_items()
    assert add_item(a," Trứng gà 10 quả ","29000")=="Trứng gà 10 quả"
    try: add_item(a,"BÁNH QUY","1000")
    except ValueError as e: assert str(e)=="Sản phẩm đã có: BÁNH QUY"
    else: assert False
    for bad in ("999","5000001","12.5","-2000","abc",""):
        try: check_price(bad)
        except ValueError as e: assert str(e)=="Giá phải là số nguyên từ 1000 đến 5000000"
        else: assert False
    assert update_price(a,"dầu ăn 1l","48000")==("Dầu ăn 1L",52000,48000)
    try: update_price(a,"Bột giặt","10000")
    except ValueError as e: assert str(e)=="Không có sản phẩm Bột giặt"
    else: assert False
    return True

def test_sort():
    a=make_items(); old=a[:]
    assert merge_sort_items(a)==[("Sữa tươi 1L",32000),("Bánh quy",39000),("Nước mắm 500ml",39000),("Dầu ăn 1L",52000),("Mì gói thùng",105000),("Gạo ST25 5kg",165000)]
    assert a==old
    one=[("Muối",5000)]; result=merge_sort_items(one)
    assert result==one and result is not one and merge_sort_items([])==[]
    return True

def test_cheapest_and_speed():
    a=make_items()
    assert cheapest(a,"3")==[("Sữa tươi 1L",32000),("Bánh quy",39000),("Nước mắm 500ml",39000)]
    for bad in ("0","7","-1","x",""):
        try: cheapest(a,bad)
        except ValueError as e: assert str(e)=="Số sản phẩm phải từ 1 đến 6"
        else: assert False
    rng=random.Random(2); big=[("SP%05d"%i,rng.randint(1,500)*1000) for i in range(50000)]
    import time
    start=time.perf_counter(); result=merge_sort_items(big); elapsed=time.perf_counter()-start
    assert len(result)==50000 and elapsed<3, "50.000 sản phẩm phải xếp trong 3 giây"
    return True

def test_cli():
    keys=["1","2"," Trứng gà 10 quả ","29000","2","bánh quy","30000","2","Muối","500","3","Gạo ST25 5kg","29000","4","2","4","8","3","Bột giặt","5000","9","5"]
    run=subprocess.run([sys.executable,"main.py"],input="\n".join(keys)+"\n",capture_output=True,text=True,encoding="utf-8",timeout=10)
    out=run.stdout
    expected=["1. Sữa tươi 1L - 32000 đ","6. Gạo ST25 5kg - 165000 đ","Đã thêm Trứng gà 10 quả","Lỗi: Sản phẩm đã có: bánh quy","Lỗi: Giá phải là số nguyên từ 1000 đến 5000000","Đã đổi giá Gạo ST25 5kg: 165000 -> 29000","1. Gạo ST25 5kg - 29000 đ","2. Trứng gà 10 quả - 29000 đ","Lỗi: Số sản phẩm phải từ 1 đến 7","Lỗi: Không có sản phẩm Bột giặt","Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.","Đang có 7 sản phẩm. Tạm biệt!"]
    pos=0
    for line in expected:
        found=out.find(line,pos); assert found>=0, "Không thấy theo thứ tự: "+line; pos=found+len(line)
    assert "Traceback" not in run.stderr
    return True

if __name__=="__main__":
    checks=[("Thêm, đổi giá, kiểm tra dữ liệu",test_business),("Merge sort, list mới, thứ tự cùng giá",test_sort),("k rẻ nhất và 50.000 sản phẩm",test_cheapest_and_speed),("Chạy main.py với dữ liệu lỗi",test_cli)]
    passed=0
    for label,func in checks:
        try: func(); print("ĐẠT      |",label); passed+=1
        except Exception as error: print("CHƯA ĐẠT |",label,"-",type(error).__name__,error)
    print("Kết quả: %d/%d mục đạt"%(passed,len(checks)))
