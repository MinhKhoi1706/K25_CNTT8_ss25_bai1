class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number: str, account_name: str):
        self.__account_number = account_number
        self.__account_name = None
        self.account_name = account_name
        self.__balance = 0

    # -------------------- Properties --------------------
    @property
    def balance(self):
        """Read-only property for account balance.

        We deliberately do not provide a setter to prevent direct
        external modification of the balance.
        """
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name: str):
        """Setter normalizes the name: trims spaces and converts to UPPER.

        If the provided name is empty (or only whitespace), the setter
        rejects the update per the requirements.
        """
        if new_name is None:
            print("Tên tài khoản không được để trống")
            return
        cleaned = new_name.strip()
        if not cleaned:
            print("Tên tài khoản không được để trống")
            return
        # Normalize to uppercase
        self.__account_name = cleaned.upper()

    # ------------------ Static & Class methods ------------------
    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        """Validate account number: must be a string of exactly 10 digits.

        This is a static method because validation does not depend on
        class state or instance state — it's a pure function.
        """
        if not isinstance(account_number, str):
            return False
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee: int):
        """Update the class-wide transaction fee.

        This is a class method because it modifies a class attribute
        that affects all instances.
        """
        cls.transaction_fee = new_fee

    # -------------------- Instance methods --------------------
    def deposit(self, amount: int):
        try:
            amount = int(amount)
        except Exception:
            print("Số tiền giao dịch phải là một số hợp lệ")
            return
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{format_currency(amount)}")
        print(f"Số dư mới: {format_currency(self.balance)}")

    def withdraw(self, amount: int):
        try:
            amount = int(amount)
        except Exception:
            print("Số tiền giao dịch phải là một số hợp lệ")
            return
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        fee = self.__class__.transaction_fee
        total = amount + fee
        if self.__balance < total:
            print(
                "Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư mới: {format_currency(self.balance)}")
            return
        self.__balance -= total
        print(f"Rút tiền thành công: -{format_currency(amount)}")
        print(f"Phí giao dịch: {format_currency(fee)}")
        print(f"Số dư mới: {format_currency(self.balance)}")

    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {self.__class__.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {format_currency(self.balance)}")
        print(
            f"Phí giao dịch: {format_currency(self.__class__.transaction_fee)}")


def format_currency(amount: int) -> str:
    """Format integer amount with thousand separators and 'VND'."""
    try:
        return f"{int(amount):,} VND"
    except Exception:
        return f"{amount} VND"


def main():
    current_account = None

    while True:
        print("===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("--- MỞ TÀI KHOẢN MỚI ---")
            while True:
                acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
                if not BankAccount.validate_account_number(acc_num):
                    print("Số tài khoản không hợp lệ!")
                    print("Số tài khoản phải gồm đúng 10 chữ số.")
                    continue
                name = input("Nhập tên chủ tài khoản: ")
                # Create account
                current_account = BankAccount(acc_num, name)
                print("Mở tài khoản thành công!")
                print(f"Số tài khoản: {acc_num}")
                print(f"Tên chủ tài khoản: {current_account.account_name}")
                break

        elif choice == "2":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
            else:
                current_account.display_info()

        elif choice == "3":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
            print("1. Nạp tiền")
            print("2. Rút tiền")
            ttype = input("Chọn loại giao dịch (1-2): ").strip()
            if ttype not in ("1", "2"):
                print("Lựa chọn không hợp lệ")
                continue
            amt_str = input("Nhập số tiền giao dịch: ").strip()
            try:
                amt = int(amt_str)
            except Exception:
                print("Số tiền giao dịch phải là một số hợp lệ")
                continue
            if ttype == "1":
                current_account.deposit(amt)
            else:
                current_account.withdraw(amt)

        elif choice == "4":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
            new_name = input("Nhập tên mới: ")
            # Setter will validate and print error if empty
            current_account.account_name = new_name
            if current_account.account_name:
                print(
                    f"Cập nhật thành công. Tên mới: {current_account.account_name}")

        elif choice == "5":
            print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
            print(
                f"Phí giao dịch hiện tại: {format_currency(BankAccount.transaction_fee)}")
            new_fee_str = input("Nhập phí giao dịch mới: ").strip()
            try:
                new_fee = int(new_fee_str)
            except Exception:
                print("Phí giao dịch phải là một số nguyên hợp lệ")
                print(
                    f"Phí giao dịch hiện tại vẫn là  {format_currency(BankAccount.transaction_fee)}")
                continue
            if new_fee < 0:
                print("Phí giao dịch không được âm")
                print(
                    f"Phí giao dịch hiện tại vẫn là  {format_currency(BankAccount.transaction_fee)}")
                continue
            BankAccount.update_transaction_fee(new_fee)
            print(
                f"Đã cập nhật phí giao dịch toàn hệ thống thành {format_currency(BankAccount.transaction_fee)}")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn 1-6.")


if __name__ == "__main__":
    main()
