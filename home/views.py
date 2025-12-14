from django.shortcuts import render
from django.core.files.storage import default_storage
from PIL import Image
import os
import pillow_heif
from pillow_heif import register_heif_opener
from pdf2docx import Converter
# import aspose.words as aw
from docx import Document
import time
from .models import Show
import fitz 

def converti(request):
    if request.method == "POST" and request.FILES.get('image'):
        uploaded_file = request.FILES['image']
        png_path = default_storage.save(f'uploads/{uploaded_file.name}', uploaded_file)
        png_full_path = os.path.join(default_storage.location, png_path)

        time.sleep(5)
        img = Image.open(png_full_path).convert('RGB')
        jpg_filename = os.path.splitext(uploaded_file.name)[0] + ".jpg"
        jpg_path = os.path.join('converted', jpg_filename)
        jpg_full_path = os.path.join(default_storage.location, jpg_path)

        os.makedirs(os.path.dirname(jpg_full_path), exist_ok=True)
        img.save(jpg_full_path, 'JPEG')
        os.remove(png_full_path)
 
        Show.objects.create(
            original_file=png_path,
            converted_file=jpg_path,
            file_type="JPG"
        )

        return render(request, 'converti.html', {
            'converted_image_url': default_storage.url(jpg_path),
            'file_format': 'JPG'
        })

    return render(request, 'converti.html')

def convertjp(request):
    if request.method == "POST" and request.FILES.get('image'):
        uploaded_file = request.FILES['image']
        jpg_path = default_storage.save(os.path.join('uploads', uploaded_file.name), uploaded_file)
        jpg_full_path = os.path.join(default_storage.location, jpg_path)
        time.sleep(5)

        img = Image.open(jpg_full_path).convert('RGB')
        png_filename = os.path.splitext(uploaded_file.name)[0] + ".png"
        png_path = os.path.join('converted', png_filename)
        png_full_path = os.path.join(default_storage.location, png_path)
        os.makedirs(os.path.dirname(png_full_path), exist_ok=True)
        img.save(png_full_path, 'PNG')
        os.remove(jpg_full_path)

        Show.objects.create(
            original_file=jpg_path,
            converted_file=png_path,
            file_type="PNG"
        )

        return render(request, 'convertjp.html', {
            'converted_image_url': default_storage.url(png_path),
            'file_format': 'PNG'
        })
    return render(request, 'convertjp.html')

def convertp(request):
    if request.method == "POST" and request.FILES.get('image'):
        uploaded_file = request.FILES['image']
        png_path = default_storage.save(f'uploads/{uploaded_file.name}', uploaded_file)
        png_full_path = os.path.join(default_storage.location, png_path)
        time.sleep(5)

        img = Image.open(png_full_path).convert('RGB')
        pdf_filename = os.path.splitext(uploaded_file.name)[0] + ".pdf"
        pdf_path = os.path.join('converted', pdf_filename)
        pdf_full_path = os.path.join(default_storage.location, pdf_path)
        os.makedirs(os.path.dirname(pdf_full_path), exist_ok=True)
        img.save(pdf_full_path, 'PDF')
        os.remove(png_full_path)

        Show.objects.create(
            original_file=png_path,
            converted_file=pdf_path,
            file_type="PDF"
        )

        return render(request, 'convertp.html', {
            'converted_image_url': default_storage.url(pdf_path),
            'file_format': 'PDF'
        })

    return render(request, 'convertp.html')

def converth(request):
    if request.method == "POST" and request.FILES.get('image'):
        uploaded_file = request.FILES['image']
        png_path = default_storage.save(f'uploads/{uploaded_file.name}', uploaded_file)
        png_full_path = os.path.join(default_storage.location, png_path)
        time.sleep(5)

        img = Image.open(png_full_path).convert('RGB')
        heic_filename = os.path.splitext(uploaded_file.name)[0] + ".heic"
        heic_path = os.path.join('converted', heic_filename)
        heic_full_path = os.path.join(default_storage.location, heic_path)
        os.makedirs(os.path.dirname(heic_full_path), exist_ok=True)
        pillow_heif.from_pillow(img).save(heic_full_path)
        os.remove(png_full_path)

        Show.objects.create(
            original_file=png_path,
            converted_file=heic_path,
            file_type="HEIC"
        )

        return render(request, 'converth.html', {
            'converted_image_url': default_storage.url(heic_path),
            'file_format': 'HEIC'
        })

    return render(request, 'converth.html')

register_heif_opener()
def converthp(request):
    if request.method == "POST" and request.FILES.get('image'):
        uploaded_file = request.FILES['image']
        
        upload_path = f'uploads/{uploaded_file.name}'
        saved_path = default_storage.save(upload_path, uploaded_file)
        saved_full_path = os.path.join(default_storage.location, saved_path)
        img = Image.open(saved_full_path).convert('RGB')

        png_filename = os.path.splitext(uploaded_file.name)[0] + ".png"
        png_relative_path = os.path.join('converted', png_filename)
        png_full_path = os.path.join(default_storage.location, png_relative_path)
        os.makedirs(os.path.dirname(png_full_path), exist_ok=True)
        time.sleep(5)

        img.save(png_full_path, 'PNG')
        os.remove(saved_full_path)

        Show.objects.create(
            original_file=saved_path,
            converted_file=png_relative_path,
            file_type="PNG"
        )
        return render(request, 'converthp.html', {
            'converted_image_url': default_storage.url(png_relative_path),
            'file_format': 'PNG'
        })

    return render(request, 'converthp.html')

def convertd(request):
    if request.method == "POST" and request.FILES.get('pdf'):
        uploaded_file = request.FILES['pdf']
        pdf_path = default_storage.save(f'uploads/{uploaded_file.name}', uploaded_file)
        pdf_full_path = os.path.join(default_storage.location, pdf_path)
        time.sleep(4)
        
         
        doc_filename = os.path.splitext(uploaded_file.name)[0] + ".docx"
        doc_path = os.path.join('converted', doc_filename)
        doc_full_path = os.path.join(default_storage.location, doc_path)
        os.makedirs(os.path.dirname(doc_full_path), exist_ok=True)
        
        cv = Converter(pdf_full_path)
        cv.convert(doc_full_path, start=0, end=None)
        cv.close()
        # doc = aw.Document(pdf_full_path)
        # doc.save(doc_full_path)

        os.remove(pdf_full_path)

        Show.objects.create(
            original_file=pdf_path,
            converted_file=doc_path,
            file_type="DOCX"
        )

        return render(request, 'convertd.html', {
            'converted_file_url': default_storage.url(doc_path),
            'file_format': 'DOCX'
        })

    return render(request, 'convertd.html')

def pdfmerge(request):
    if request.method == "POST" and request.FILES.getlist('pdfs'):
        uploaded_files = request.FILES.getlist('pdfs')
        pdf_paths = []

       
        for uploaded_file in uploaded_files:
            pdf_path = default_storage.save(f'uploads/{uploaded_file.name}', uploaded_file)
            pdf_full_path = os.path.join(default_storage.location, pdf_path)
            pdf_paths.append(pdf_full_path)

        time.sleep(5)  

        
        merged_filename = "merged_output.pdf"
        merged_path = os.path.join('merged', merged_filename)
        merged_full_path = os.path.join(default_storage.location, merged_path)
        os.makedirs(os.path.dirname(merged_full_path), exist_ok=True)

        merged_pdf = fitz.open()
        for pdf_file in pdf_paths:
            with fitz.open(pdf_file) as pdf:
                merged_pdf.insert_pdf(pdf)
        merged_pdf.save(merged_full_path)
        merged_pdf.close()

        
        for file_path in pdf_paths:
            os.remove(file_path)


        return render(request, 'merged.html', {
            'converted_file_url': default_storage.url(merged_path),
            'file_format': 'PDF'
        })
    return render(request, 'merged.html')

def pdfedit(request):
    if request.method == "POST" and request.FILES.get('pdf'):
        uploaded_file = request.FILES['pdf']

        # Step 1: Save uploaded PDF
        pdf_path = default_storage.save(f'uploads/{uploaded_file.name}', uploaded_file)
        pdf_full_path = os.path.join(default_storage.location, pdf_path)

        time.sleep(4)  # Optional delay

        # Step 2: Define output path
        edited_filename = f"edited_{uploaded_file.name}"
        edited_path = os.path.join('edited', edited_filename)
        edited_full_path = os.path.join(default_storage.location, edited_path)
        os.makedirs(os.path.dirname(edited_full_path), exist_ok=True)

        # Step 3: Open and edit PDF
        doc = fitz.open(pdf_full_path)
        first_page = doc[0]
        first_page.insert_text((100, 100), "📌 This PDF has been edited!", fontsize=14, color=(1, 0, 0))
        doc.save(edited_full_path)
        doc.close()

        # Step 4: Delete original uploaded file
        os.remove(pdf_full_path)

        # Step 5: Return edited PDF URL
        return render(request, 'edited.html', {
            'converted_file_url': default_storage.url(edited_path),
            'file_format': 'PDF'
        })

    return render(request, 'edited.html')
def ex(request):
    return render(request,'ex.html')


