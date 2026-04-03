from django.shortcuts import render

# Create your views here.

def mainpage(request):
    context = {
        'generation': 14,                   
        'info': {                           
            'weather': '맑음',
            'feeling': '빨리 뒷풀이가 가고 싶음.',
            'note': '좀만 더 화이팅!'
        },
        'shortcuts': [
            'ctrl+shift+R: 새로고침(ctrl+R보다 더 센 새로고침)',
            'ctrl+shift+Z: 다시 되돌리기(cril+Z: 되돌리기)',
            'views.py에 내가 작성할 내용을 적고 urls.py는 그 view로 연결할 수 있게 함',
            'html을 만들어서 화면이 어떻게 구성됐는지 확인',
            '상속을 통해서 반복되는 코드를 효율적으로 합치기=base.html',     
            '필터는 변수랑 같이 쓰면서 내가 원하는 형태로 변환 가능',          
            '상속 중에서 extends 태그는 맨 첫 줄',
            'navbar 상속도 비슷하지만, 상속하려는 부분이 여러 개일 때 각각 분리해서 저장하는 것',
            'image 폴더 가져올 때는 그냥 내 파일에서 끌어오면 됨'
        ]
    }
    return render(request, 'main/mainpage.html', context)

def secondpage(request):
    context = {
        'info' : {
            'name': '이희수',
            'age': '23살',
            'note': '멋사 파이팅!! 열심히 하겠습니다!'
        }
    }
    return render(request, 'main/secondpage.html', context)