// SEARCH FUNCTION

const searchInput = document.getElementById('searchInput');

if(searchInput){

    searchInput.addEventListener('keyup', () => {

        let filter =
            searchInput.value.toLowerCase();

        let cards =
            document.querySelectorAll('.coffee-card');

        cards.forEach(card => {

            let title =
                card.querySelector('h2')
                .innerText
                .toLowerCase();

            if(title.includes(filter)){

                card.style.display = 'block';

            }
            else{

                card.style.display = 'none';

            }

        });

    });

}


// VOTE FUNCTION

function voteCoffee(id){

    fetch(/vote/${id}, {

        method:'POST'

    })

    .then(response => response.json())

    .then(data => {

        if(data.success){

            document.getElementById(

                votes-${id}

            ).innerText = data.votes;

            document.getElementById(

                'totalVotes'

            ).innerText = data.total_votes;

            showToast(
                '✅ Vote Added Successfully'
            );

        }

    });

}


// TOAST NOTIFICATION

function showToast(message){

    let toast =
        document.createElement('div');

    toast.innerText = message;

    toast.style.position = 'fixed';

    toast.style.bottom = '20px';

    toast.style.right = '20px';

    toast.style.background = '#00cc88';

    toast.style.color = 'white';

    toast.style.padding = '15px 25px';

    toast.style.borderRadius = '12px';

    toast.style.zIndex = '9999';

    toast.style.fontWeight = '600';

    toast.style.boxShadow =
        '0 10px 25px rgba(0,0,0,0.3)';

    document.body.appendChild(toast);

    setTimeout(() => {

        toast.remove();

    }, 2000);

}


// SMOOTH SCROLL ANIMATION

window.addEventListener('scroll', () => {

    const cards =
        document.querySelectorAll('.coffee-card');

    cards.forEach(card => {

        const cardTop =
            card.getBoundingClientRect().top;

        if(cardTop < window.innerHeight - 100){

            card.style.opacity = '1';

            card.style.transform =
                'translateY(0px)';

        }

    });

});


// INITIAL CARD ANIMATION

window.onload = () => {

    const cards =
        document.querySelectorAll('.coffee-card');

    cards.forEach(card => {

        card.style.opacity = '0';

        card.style.transform =
            'translateY(40px)';

        card.style.transition =
            '0.6s';

    });

}