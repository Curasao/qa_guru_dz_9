from demo_qa_tests.pages.registration_page import RegistrationPage


def test_form_submission(setup_browser):
    registration_page = RegistrationPage()

    # Открываем страницу
    registration_page.open()

    # Заполняем форму с правильной последовательностью
    (registration_page
     .fill_first_name('Carla')
     .fill_last_name('Johnson')
     .fill_email('Johnson@gmail.com')
     .set_gender('Female')
     .fill_phone_number('7788995511')
     .fill_birthday('August', '1995', '05')  
     .set_subject_by_enter('English')
     .set_hobby('Reading')
     .upload_picture('butterfly.jpg')
     .fill_current_address('South Street PA Philadelphia 19147')
     .choose_location('NCR', 'Delhi')
     .submit_form())

    # Проверяем результаты
    registration_page.should_have_registered_user_with(
        'Carla Johnson',
        'Johnson@gmail.com',
        'Female',
        '7788995511',
        '05 August,1995',
        'English',
        'Reading',
        'butterfly.jpg',
        'South Street PA Philadelphia 19147',
        'NCR Delhi'
    )