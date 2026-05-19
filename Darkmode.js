function toggleDarkMode(){

    document.body.classList.toggle(
        'light-mode'
    );

    let mode =
        document.body.classList.contains(
            'light-mode'
        );

    if(mode){

        localStorage.setItem(
            'theme',
            'light'
        );

    }
    else{

        localStorage.setItem(
            'theme',
            'dark'
        );

    }

}


// LOAD SAVED THEME

window.onload = () => {

    let savedTheme =
        localStorage.getItem('theme');

    if(savedTheme === 'light'){

        document.body.classList.add(
            'light-mode'
        );

    }

}