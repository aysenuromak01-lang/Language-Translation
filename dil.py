import streamlit as st
from deep_translator import GoogleTranslator

# 1. Başlık ve Açıklamalar
st.title("🌐 Çok Dilli Dil Çevirmeni (Language Translator)")
st.write("Herhangi bir dilde yazdığınız metni, seçtiğiniz hedef dile anında çevirin.")

# 2. Kullanıcı Metin Giriş Alanı
user_text = st.text_area("Çevrilmesini istediğiniz metni buraya yazın:", 
                         value="Language translator is an amazing tool for learning new languages.")

# 3. Hedef Dil Seçenekleri Sözlüğü
languages_dict = {
    "Türkçe": "tr",
    "İngilizce": "en",
    "Fransızca (French)": "fr",
    "Almanca (German)": "de",
    "İspanyolca (Spanish)": "es",
    "İtalyanca (Italian)": "it",
    "Arapça (Arabic)": "ar"
}

# Kullanıcıya hedef dil seçimi sunma
selected_lang = st.selectbox("Hedef Dili Seçin:", options=list(languages_dict.keys()))
target_code = languages_dict[selected_lang]

# 4. Çeviri Butonu ve İşlemi
if st.button("Metni Çevir"):
    if user_text.strip() != "":
        with st.spinner("Çeviri işlemi yapılıyor, lütfen bekleyin..."):
            try:
                # Otomatik dil algılama (auto) ve seçilen hedef dile çeviri
                translator = GoogleTranslator(source='auto', target=target_code)
                translated_text = translator.translate(user_text)
                
                # Başarılı sonucu ekrana basma
                st.success("✨ Çeviri Başarıyla Tamamlandı!")
                st.markdown(f"**🔮 Çeviri Sonucu ({selected_lang}):**")
                st.info(translated_text)
                
            except Exception as e:
                st.error(f"Çeviri sırasında teknik bir hata oluştu: {e}")
    else:
        st.warning("Lütfen çeviri yapmak için bir metin girin.")
