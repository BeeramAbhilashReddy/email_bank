import send_single_email
import send_bulk_emails


# main start
if __name__ == "__main__":
     print("select type emails send\n 1. single email send \n 2.Bulu email send")
     choice = int(input("please select your type of email send:"))
     if choice==1:
          receiver_email = input("Enter receiver email:")
          subject = input("Enter subject of an email:")
          body = input("Enter body of an email:")
# send single main function call
          send_single_email.single_sender(
               to_email=receiver_email,
               subject= subject,
               body= body
    )
     elif choice == 2:
          receiver_email_list = list(input("Enter the emails seperated by coma:").split(","))
          subject = input("Enter subject of an email:")
          body = input("Enter body of an email:")
     #send bulk email function call 
          send_bulk_emails.send_bulk_emails(
               to_email=receiver_email_list,
               subject=subject,
               body=body

          
     )
     print(f"email send successfully to {receiver_email}")