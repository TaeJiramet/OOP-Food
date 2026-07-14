from menu_data import get_predefined_menus

if __name__ == "__main__":
    # ดึงข้อมูลเมนูอาหารทั้งหมด 100 รายการ
    menus = get_predefined_menus()
    
    while True:
        print("\n" + "=" * 50)
        print("          ระบบจัดการเมนูและสูตรอาหารตามสั่ง")
        print("=" * 50)
        print(" 1. แสดงรายชื่อเมนูทั้งหมด (ชื่อ และ ประเภท)")
        print(" 2. ค้นหาสูตรอาหารด้วยชื่อเมนู")
        print(" 3. ปิดโปรแกรม")
        print("-" * 50)
        
        choice = input("กรุณาเลือกเมนูระบบ (1-3): ").strip()
        
        if choice == "1":
            print("\n" + "--- รายชื่อเมนูอาหารทั้งหมด ---")
            for idx, menu in enumerate(menus, 1):
                # แสดงแค่ชื่อและประเภทก่อนตามต้องการ เพื่อความสะอาดและไม่รกตา
                print(f"[{idx}] {menu.get_name()} ({menu.get_category()})")
            
            try:
                select = int(input("\nกรอก 'หมายเลขเมนู' ที่ต้องการดูสูตร (หรือพิมพ์ 0 เพื่อกลับหน้าหลัก): "))
                if 1 <= select <= len(menus):
                    print("\n" + "*" * 40)
                    menus[select - 1].display()  # ดึงสูตรเฉพาะอันที่เลือกขึ้นมาดูอย่างละเอียด
                    print("*" * 40)
                    input("\nกด Enter เพื่อกลับไปหน้าหลัก...")
                elif select == 0:
                    continue
                else:
                    print("❌ ไม่มีหมายเลขเมนูนี้")
                    input("\nกด Enter เพื่อกลับไปหน้าหลัก...")
            except ValueError:
                print("❌ กรุณากรอกเฉพาะตัวเลขเท่านั้น")
                input("\nกด Enter เพื่อกลับไปหน้าหลัก...")
                
        elif choice == "2":
            keyword = input("\nกรอกชื่อเมนูที่ต้องการค้นหา (เช่น 'กะเพรา'): ").strip()
            # ค้นหาเมนูที่มีคำสำคัญนั้น ๆ
            matches = [(idx, menu) for idx, menu in enumerate(menus, 1) if keyword in menu.get_name()]
            
            if matches:
                print(f"\n🔍 พบเมนูที่เกี่ยวข้อง {len(matches)} รายการ:")
                for idx, menu in matches:
                    print(f"[{idx}] {menu.get_name()} ({menu.get_category()})")
                
                try:
                    select = int(input("\nกรอก 'หมายเลขเมนู' ที่ต้องการดูสูตร (หรือพิมพ์ 0 เพื่อกลับหน้าหลัก): "))
                    match_dict = {idx: menu for idx, menu in matches}
                    if select in match_dict:
                        print("\n" + "*" * 40)
                        match_dict[select].display()
                        print("*" * 40)
                        input("\nกด Enter เพื่อกลับไปหน้าหลัก...")
                    elif select == 0:
                        continue
                    else:
                        print("❌ หมายเลขที่คุณเลือกไม่ได้อยู่ในรายการค้นหา")
                        input("\nกด Enter เพื่อกลับไปหน้าหลัก...")
                except ValueError:
                    print("❌ กรุณากรอกเฉพาะตัวเลขเท่านั้น")
                    input("\nกด Enter เพื่อกลับไปหน้าหลัก...")
            else:
                print("❌ ไม่พบเมนูที่เกี่ยวข้องกับคำนี้")
                input("\nกด Enter เพื่อกลับไปหน้าหลัก...")
                
        elif choice == "3":
            print("\nขอบคุณที่ใช้งานระบบ! ขอให้สนุกกับการทำอาหารนะครับ 🍳")
            break
        else:
            print("❌ เลือกเมนูไม่ถูกต้อง กรุณาพิมพ์ 1, 2 หรือ 3")
            input("\nกด Enter เพื่อเริ่มต้นใหม่...")